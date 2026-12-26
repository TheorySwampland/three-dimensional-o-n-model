# 开迹条数投影后的同终点检验

**研究推导，待复核。** 在[真实接合的导数](contact.md#二次谐波的场强导数)中，不能把相遇量与共同配偶数的协方差丢掉。本页把它正交分解，先完整扣掉开迹总条数，再以纵向响应和小圈数衡量余量。

## 计数矩阵

有限平移不变环面，体积 $V$，齐次纵场 $h>0$，一、二次谐波分别记为 $M=U_1$、$U=U_2$，$U_k=\langle\cos k\theta_0\rangle_h$。记 $\dot F=h\partial_h F$，另用 $M'''$ 表普通三阶导数。置
$$
 \begin{aligned}
  \Lambda&=VhM, & a&=\dot{\log M},&
  b_k&=\dot{\log U_k},\\
  d&=(1+a)/2, & c&=da+\dot a/2,&
  v&=a+h^3M'''/(6M).
 \end{aligned}
$$

沿用开迹数 $N$、第二份与第一份共有的端点对数 $B_*$ 和只对第二份取条件均值后的 $B$。有
$$
      EN=\Lambda,\quad EB=\Lambda a,\qquad
      \Lambda^{-1}\operatorname{Cov}\binom NB
                =\begin{pmatrix}d&c\\c&v-j\end{pmatrix},
                                                                      \tag{1}
$$
其中
$$
        j=\frac{2E C_4+E(B_*-B)^2}{\Lambda}\ge0 .
$$
这里 $C_4$ 为[两套端点匹配合并后的交替圈](../antibubble/cycle.md#双份图及交替圈)中恰有四枚标号的圈数。首两项是[终点概率矩](../../lee/partner.md#两次独立配对)，再对 $\log h$ 求导等于与 $2N$ 取协方差，给出 $d,c$。对最后一项，在
$$
          E\prod_{\Gamma}(1+t^{|\Gamma|})
               =\frac{Z(h+th)Z(h-th)}{Z(h)^2}
$$
两侧取对数后比较 $t^4$ 项。左边给 $E C_4+(\operatorname{Var} B_*-EB_*)/2$，右边给 $V h^4 M'''/12$。再用条件方差公式得 (1)。

## 两种局部取样

用 $k=1,2$，在每个点上分别取总开迹份额和不同开迹的相遇权，
$$
  S_{1,x}=\sum_\gamma R_{\gamma,x},\qquad
  S_{2,x}=\sum_{\gamma\ne\eta}R_{\gamma,x}R_{\eta,x},\qquad
                 S_k=\sum_x S_{k,x}.
$$
记 $A_k$ 为每项乘上被选中各条迹的配偶概率之和，再对点及各项求和取期望，故 $A_2$ 即[同终点量](contact.md#交点上的两次配对)中取 $w=1$。令
$$
  \mathcal C_k=\frac{hM}{U_k^2}\sum_x
       \operatorname{Cov}_h(\cos k\theta_0,\cos k\theta_x),\qquad
  \mathcal D_k=\frac{hM}{V U_k^4}E\operatorname{Var}(S_k\mid n).
$$
则有
$$
 \boxed{\qquad
   \left(\frac{2k A_k}{V U_k^2}
         +\dot b_k-b_k-\frac{c b_k}{d}\right)^2
      \le \left(2\mathcal C_k+\mathcal D_k-\frac{b_k^2}{d}\right)
                          \left(v-j-\frac{c^2}{d}\right).
       \qquad}                                                      \tag{2}
$$
右侧可用 $j=0$ 放宽。特别 $\mathcal C_1=a$。在[上文的假设](block.md#齐次场)下若 $q=hM s^3\to0$，热力学极限中的 $\mathcal D_1$ 趋零，由[总份额的条件方差 (1)](../amplitude/share.md#两方向的共同底图)直接受 $2e$ 控制。$\mathcal D_2$ 可用[远距离平方和 (6)](square.md#只留远距离的平方和)，需要实际的二次谐波输入，式 (2) 没有预先假设它趋零。

为证，先有
$$
     E S_k=V U_k^2,\qquad
     \operatorname{Cov}(S_k,N)=V U_k^2 b_k,\qquad
     \operatorname{Cov}(S_k,B)=2k A_k+V U_k^2(\dot b_k-b_k).
                                                                     \tag{3}
$$
首式分别用一次、两次接合，第二式直接求导。第三式对 $k=2$ 已在前文证明。对 $k=1$ 在 $\cos 2\delta_x$ 的一枚接合上，同样取两份物理场 $h(1\pm t)$ 的 $t^2$ 系数。若调到第二轴的两个场端都在这条开迹上，原来乘一改为乘负一，其余贡献来自未标记迹。故在 $E S_1 B$ 中须扣掉 $2 A_1$，由 $M(h+th) M(h-th)$ 得到第三式。

另记 $C_{k,x}$ 为 $\mathcal C_k$ 求和中的纵向协方差，$L_{k,x}=\langle \sin k\theta_0\sin k\theta_x\rangle_h$。和差角各读一次给
$$
 \operatorname{Cov}\big(E[S_{k,0}\mid n],E[S_{k,x}\mid n]\big)
                  =2 U_k^2 C_{k,x}+C_{k,x}^2-L_{k,x}^2
                  \le 2U_k^2 C_{k,x}.
$$
确实 Ginibre 给 $C_{k,x}\ge0$。同时 $C_{k,x}-L_{k,x}=\langle z_0^k z_x^k\rangle_h-U_k^2\le0$，由接到共同自由点的[同汇点次乘](../../switch/visit/bridge.md#软二矩)即可，位置相同时也成立。因此 $\operatorname{Var}(S_k)hM/(V U_k^4)\le 2\mathcal C_k+\mathcal D_k$。将 $S_k,B$ 分别扣掉在常数和 $N$ 上的正交投影，代入 (1)、(3) 使用 Cauchy 即得 (2)。

## 一阶读数留下的正项

考虑 $q\to0$、$M\asymp a_s$ 的场列，假设全格距磁极限。若沿该列
$$
          a\to\alpha,\qquad \dot a,\ddot a\to0,
$$
则
$$
  \liminf_h\liminf_{\rm vol}\frac{2A_1}{VM^2}
    \ge \alpha(1+\alpha)-
       \sqrt{\frac{2\alpha}{1+\alpha}
             \left(\alpha+\frac{\alpha(1-\alpha)(2-\alpha)}6
                               -\frac{(1+\alpha)\alpha^2}2\right)} .
                                                                     \tag{4}
$$
对 $3\alpha^3+11\alpha^2+15\alpha>5$ 右侧严格正。取 (2) 的 $k=1,j=0$，用 $h^3 M'''/M=\ddot a+3(a-1)\dot a+a(a-1)(a-2)$ 即证。每个正场的热力学极限及磁导数可由[右半平面界](frequency.md#终点方差的必要下界)过极限。以上结论在有正则变化的齐次磁化时尤其适用，因 $M(h e^w)/M(h)$ 在小复盘上一致有界，若实轴邻域趋于 $e^{\alpha w}$ 则导数也收敛。

式 (4) 是按一枚时间选开迹的结论。到实际相遇还须给同条迹另配一条共访的开迹，而 $\alpha$ 的附加条件也没有从磁场全格距极限推出。
