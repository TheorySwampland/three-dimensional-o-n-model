# 除去一张平面模长后的相位预测

**研究推导，待复核。** 采用[任意小熵律下的相位预测](free.md)的假设和 $a,e$，记
$B=(4a+2e)/3$。除了原三维最近邻格，也允许在每条格边 $ij$ 插入一个高斯点 $p$，给定真实自旋后独立取
$$
             C_p=\beta(s_i+s_j)+\sqrt\beta\,G_p
$$
其中 $G_p$ 为各实坐标独立的标准高斯。取两张正交平面，用 $A_i,B_i$ 表示各点的实际复坐标，原点和辅助点都包含在内。下文有下标的 $B_i$ 与幂 $B$ 分开。记
$$
      \theta_i=\arg A_i,\quad\phi_i=\arg B_i,\qquad
      U_{ij}=\cos(\theta_i-\phi_j),\quad
      W_{ij}=\cos(2\theta_i-2\phi_j).
$$
记录 $\mathcal R$ 可读全图两张模长和其余分量。设 $\nu$ 的每原点相对熵在体积极限上不超过 $C t^2$，基准用实际普通联合律。令 $p_i=\mathbb E_\nu[U_{ii}\mid\mathcal R]$。则对任何
$0<K<(2-B)/2$，$0<t\le1/2$ 有
$$
   \boxed{\qquad
       \limsup_n n^{-1}\sum_i
           \mathbb E_\nu\frac{p_i^2}{(|A_i|\vee t^K)^2}
            \le C_K t^B \log(2/t).
            \qquad}                                                 \tag{1}
$$
$n$ 是原体积。可以把分母换为另一张模长，或只读含相应模长的部分记录。若只对高斯点求和，或者图上没有高斯点，均无需对数。特别允许 $K=0.52$ 以及单平面真实提升的整个旋转族。求和对坏点任意删项也成立。

## 跨一条边的谐波

令 $\mathcal E$ 表示图上全部有向邻点对，插入高斯点时取细分后的边。普通联合律记为 $\mu^+$。有
$$
 \begin{aligned}
 \limsup_n n^{-1}\log\mathbb E_{\mu^+}
                  \exp\left(v\sum_{ij\in\mathcal E}U_{ij}\right)
           &\le C |v|^{1/(1-a)},\\
 \limsup_n n^{-1}\log\mathbb E_{\mu^+}
                  \exp\left(v\sum_{ij\in\mathcal E}W_{ij}\right)
           &\le C |v|^{1/(1-e)} .
 \end{aligned}                                                       \tag{2}
$$
无辅助点时，把每一项写为
$\Re(A_i^k\bar B_j^k)/(|A_i|^k |B_j|^k)$，$k=1,2$。按[四轴分解](unit.md#二次与四次读数)及 Hölder 分成每次在各平面取 $k$ 根不同实轴的单项式。每个多点矩均可用[格边读数移腿 (4)](wire.md#还原到格边上的有界多项式)，其中分母只把该实分量乘积改成单位角分量乘积。在限制触及点各绝对坐标都有固定下界的步骤中，已归一的角分量至多为一，在限制后相应的未归一坐标乘积至少为固定正数。因此去掉分母和沿格边移腿仍只按出现次数付固定倍数。由格点的谐波幂即得。

有一个辅助点时，先按每条原边至多取一项分为固定多组。每个子集上的相位矩仍非负，且可以用每个点固定倍数的代价在辅助点补回模长的 $k$ 次幂。确实按[辅助点的模长比较](wire.md#在每条边只选一个点)，这时基础模长只是独立高斯的模长，所有角边展开系数为 $I_l$，无需 $I_l/I_0$。给定原自旋，在每条边所选的一项中把 $C_p$ 的该次复幂换成均值 $\beta(s_i+s_j)$ 的复幂。剩余量一致有界。按[从一次读数恢复指数 (3)](wire.md#还原到格边上的有界多项式)先用 $1+v U_{ij}$ 或 $1+v W_{ij}$，再把补回模长后的有界读数指数化。现为一端保留单位角、另一端取两格点线性组合的谐波，按上一段同样办理。

## 辅助图上的一次角分部

给定 $\mathcal R$，在普通两层角图加上任意非负层间耦合
$\sum_i s b_i U_{ii}$，其中 $s>0$，$b_i$ 可以按整份记录选择。普通角图在原图的层内系数为 $J_{ij}=\beta$，插入单个高斯点时只在细分边上取 $J_{ij}=1$。不改变 $\nu$ 的 $\mathcal R$ 边缘。记辅助联合律为 $\widehat\nu$，其条件均值用角括号，令
$$
                         q_{ij}=\langle U_{ij}\rangle\ge0 .
$$
若辅助律每点相对熵上极限为 $d'$，由整数荷弦矩界 $q_{ij}^4\le\langle W_{ij}\rangle$、(2) 和熵变分，按[辅助角图](free.md#用辅助角图选择系数)有
$$
          \limsup_n n^{-1}\mathbb E\sum_{ij\in\mathcal E} q_{ij}^2
                                       \le C (d')^{B/2}.             \tag{3}
$$
注意此处控制的是角图中**不同层、不同位置**的两个点。

关于 $\theta_i$ 在 $\sin(\theta_i-\phi_i)$ 上分部，
$$
 \begin{aligned}
  q_{ii}
     ={}&s b_i\langle\sin^2(\theta_i-\phi_i)\rangle\\
      &+\frac12\sum_{j:j\sim i} J_{ij}|A_i A_j|
          \left[q_{ji}-\langle\cos(2\theta_i-\phi_i-\theta_j)\rangle\right]\\
     \le{}&s b_i+\frac12\sum_{j:j\sim i}J_{ij}|A_i A_j| q_{ji}.
 \end{aligned}                                                       \tag{4}
$$
高荷项由铁磁圆周的非负 Fourier 系数逐项非负。这正给出所缺的一次本点模长。

## 选取权并闭合

写 $r_i=|A_i|\vee t^K$，$s=t^{2-B}$，取
$$
        b_i=|p_i|/r_i^2,\qquad
        P=\limsup_n n^{-1}\mathbb E\sum_i p_i^2/r_i^2,\qquad
        Q=\limsup_n n^{-1}\mathbb E\sum_i q_{ii}^2/r_i^2 .
$$
如[带号角配分的熵变分](free.md#用辅助角图选择系数)，用 $s b_i\operatorname{sgn}p_i$ 作条件测试，再将系数取绝对值，有
$$
                 P\le Ct^2/s+\sqrt{P Q},\qquad
                 d'\le Ct^2+s\sqrt{P Q}.                            \tag{5}
$$
权在每个固定 $t$ 下有界即可。在 (4) 平方除以 $r_i^2$ 后，首项平均至多 $C s^2 t^{-4K}P$。第二项用有界度和 (3)。若邻点为高斯点，把 $|A_j|^2$ 截在 $C_0\log(2/t)$，其余在辅助律下的平均至多 $C(d'+t^2)$。事实上给定原自旋后高斯点独立，均值一致有界，截断尾和乘固定小正常数的对数矩母函数每体积至多 $Ct^2$。熵变分即可，亦可在原 $\nu$ 下计算，因为只用到记录，这样上界为 $Ct^2$。所以
$$
                Q\le C s^2 t^{-4K}P
                        +C\log(2/t)\,(d')^{B/2}+Ct^2 .               \tag{6}
$$
由 (5)，$P\le Ct^B+C Q$，$d'\le C(t^2+s Q)$。$s^2t^{-4K}=o(1)$，吸收后
$$
                 1+Q/t^B\le C\log(2/t)(1+Q/t^B)^{B/2}.
$$
为得到 (1) 所列单个对数，在有高斯邻点时把 (5) 之前的 $s$ 改为 $t^{2-B}/\log(2/t)$。于是
$P\le C t^B\log(2/t)+C Q$，$d'\le C(t^2+s Q)$ 仍成立，(6) 给
$$
        1+Q/(t^B\log(2/t))
                 \le C[1+Q/(t^B\log(2/t))]^{B/2}.
$$
这就得到 (1)。只对高斯点测量时在其余点置 $b_i=0$，$P,Q$ 只对被测点求和，邻点均有界，无需任何截断或对数。
