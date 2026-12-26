# 联合谱锥给复切向漂移的逐步收缩

**研究推导，待复核。** 在概率空间上取平稳可逆 Markov 算子 $P$，$0\le P\le I$。令 $T_1,\ldots,T_m$ 为保测平移，彼此以及与 $P$ 对易，记 $T_j=e^{i p_j}$，$|p_j|\le\pi$。假设联合谱上
$$
                        \sum_j |p_j|\le C_0(1-P).
$$
这适用于[真整层的正转移和切向平移](../../ward/flux/cone.md#联合谱的下界)，因为动量有界。对 $z,w_j\in\mathbb C$ 及 $b_j\ge0$，置
$$
  \mathcal A=z(P-1)+
       \sum_{j=1}^m\left[
             b_j\left(\frac{T_j+T_j^*}2-1\right)
                  +w_j\frac{T_j-T_j^*}2\right].
$$
给定 $2\le q<\infty$。若
$$
    |\operatorname{Re}w_j|\le b_j,\qquad
     |\operatorname{Im}z|+\max_j|\operatorname{Im}w_j|
                                      \le c_q\operatorname{Re}z      \tag{1}
$$
且 $c_q>0$ 充分小，则对所有实 $s\ge0$，
$$
                \boxed{\qquad\|\exp(s\mathcal A)\|_{q\to q}\le1.\qquad}  \tag{2}
$$
$c_q$ 只依赖于 $q,C_0$。在实参数上，这是法向按 Poisson 步数传播、各切向轴独立以正负跳率 $(b_j\pm w_j)/2$ 运动。虚漂移的控制保留常数一，因而允许按原格步数反复改变各参数，并在中间插入模至多一的复乘子。反复使用仅有统一上界的单段延拓没有这一性质。

## 二阶谱锥控制非线性试验

对于复 $u\in L^q$ 写
$$
         U=|u|^{q-2}u,\qquad V=|u|^{(q-2)/2}u,\qquad
                   E_q=\operatorname{Re}\langle U,(1-P)u\rangle ,
$$
内积的第一槽取共轭。由可逆性，
$$
 |\operatorname{Im}\langle U,(1-P)u\rangle|\le(q-1)E_q,\qquad
             \langle V,(1-P)V\rangle\le (q/2)^2 E_q .
                                                                    \tag{3}
$$
事实上取转移前后的两数 $a,b$，按[复时间收缩](propagation.md#复时间的四阶控制)沿线段积分 $U$ 的二维实导数，得第一式及实部的下界
$|a-b|^2\int_0^1 |b+t(a-b)|^{q-2}\,dt$。$V$ 的差用其导数上界 $(q/2)|u|^{(q-2)/2}$ 和 Cauchy，平方后即受该下界乘 $(q/2)^2$ 控制。

对单个 $T=T_j$，记 $u'=Tu$、$r=(q-2)/2$。由平移不变性，
$$
  \operatorname{Im}\langle U,(T-T^*)u/2\rangle
      =\tfrac12 E[(|u|^{2r}+|u'|^{2r})\operatorname{Im}(\bar u u')].
$$
减去 $\operatorname{Im}\langle V,T V\rangle$ 后，绝对值至多为
$$
      \tfrac12 E[(|u|^r-|u'|^r)^2 |u| |u'|]
                                    \le \tfrac12\|(T-1)V\|_2^2 .
$$
最后一步在 $a\ge b\ge0$ 时用 $\sqrt{ab}(a^r-b^r)\le a^{r+1}-b^{r+1}$，$r=0$ 时差为零。

对 $j$ 相加，联合谱锥及 (3) 因而给出
$$
   \sum_j|\operatorname{Im}\langle U,(T_j-T_j^*)u/2\rangle|
         \le C \left\langle V,\Big(\sum_j|p_j|\Big)V\right\rangle
         \le C_q E_q .                                              \tag{4}
$$
只需 $|\sin p_j|+1-\cos p_j\le C|p_j|$。实切向部分是 $T_j-1,T_j^*-1$ 的非负组合，与 $U$ 配对的实部非正。故 (1)、(3)、(4) 使
$\operatorname{Re}\langle U,\mathcal A u\rangle\le0$。
将 $u$ 换成 $\exp(s\mathcal A)f$，左边乘 $q$ 恰为其 $q$ 阶范数的 $q$ 次方对 $s$ 的导数，得 (2)。

## 各步共用的随机路径

取实 $z_k\ge0$ 及 $w_{k,j}$，$|w_{k,j}|\le b_{k,j}$。把第 $k$ 步的指数取为 $\exp(\mathcal A_k)$。若实际平稳链是格层链，沿第 $k$ 步的法向 Poisson 增量和各向切向正负 Poisson 增量均独立，则有
$$
      E\!\left[\prod_{k=1}^n f_k(\tau_{Y_k} X_{N_k})\ \middle|\ X_0\right]
         = \exp(\mathcal A_1) M_{f_1}\cdots
                                  \exp(\mathcal A_n) M_{f_n}\,1 .
$$
$N_k,Y_k$ 分别为累计步数和累计切向位移。这里从终时向前逐步取条件均值，用格层转移的平移不变性即可。每步平均法向增量为 $z_k$，各切向平均增量为 $w_{k,j}$，方差为 $b_{k,j}$。若 $n=O(L)$ 且所有参数有界，所有采样位置与其均值的均方偏差逐时刻至多 $C L$，宏观坐标上的均方偏差为 $O(1/L)$。在具有单层连续性的尺度上，可据此对整段磁窗作[时间及切向的共同变形](shear.md)。
