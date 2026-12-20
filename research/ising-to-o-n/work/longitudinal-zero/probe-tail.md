# 截断误差的一条后缀

沿用[正倾斜试验](probe-tilt.md)的 $H,\tau,K,T,g$。令 $\phi_i$ 为取 $H=1$ 时的 $g_i$，用 $\omega$ 记次数表，$\nu_j$ 为该表在 $j$ 的两色总次数。对普通游走 $\pi:j\to a$，记
$$
     D_\pi(\omega)=\frac{h_a B_\pi}
                   {\prod_x(\nu_x+2)_{d_x(\pi)}} ,
$$
其中 $B_\pi$ 是沿路边权之积，$d(\pi)$ 为含首尾的访问次数，只加到第一轴上，允许零长路。则有逐表公式
$$
 \boxed{\quad
    \phi_i(\omega)-g_i(\omega)
      =\sum_{j,\pi:j\to a} D_\pi(\omega)
          (\nu_j+1+d_j(\pi))\,
                  T_{ij}\big(\omega+d(\pi)-\delta_j\big).
      \quad}                                                        \tag{1}
$$
求和遍及所有终点 $a$。特别右边在每个表上非负，不需要该表的波函数系数为正。

事实上，将 $T_{ij}=\tau_j K_{ij}$ 的路径展开代入。每个 $i\to a$ 的完整游走 $\Gamma$ 都按所有切分位置出现一次。切点 $j$ 在前缀和后缀 $\pi$ 各出现一次。上升阶乘在其余点直接合并，在 $j$ 则多一项 $\nu_j+1+d_j(\pi)$，由 (1) 的显式因子消去。写 $\omega'=\omega+d(\pi)-\delta_j$。除去 $D_\Gamma(\omega)$ 后剩余的因子为
$$
 \frac{H(\omega+d(\Gamma))}{H(\omega')}\tau_j(\omega')
         =H(\omega+d(\Gamma))
               \left[\frac1{H(\omega+d(\pi))}-\frac1{H(\omega')}\right].
$$
按后缀的长度望远镜，得到 $1-H(\omega+d(\Gamma))/H(\omega)$，即证 (1)。因各项非负，重排合法。

若 $\phi_j(\omega)>0$，可归一化 $D_\pi(\omega)/\phi_j(\omega)$ 为该点的一条后缀概率。定义
$$
      A_{ij}(\omega)=
        \mathbb E_{\rm 后缀}
             [(\nu_j+1+d_j(\pi))T_{ij}(\omega+d(\pi)-\delta_j)] .
$$
其余处取零。按真实次数律 $\mathbb P$ 平均 (1)，再用[未停止速度及其一阶公式](probe-stop.md#交错和只读一条迹)，有
$$
      \mathbb E_{\mathbb P}\sum_j\phi_j A_{ij}
                = m_i-\mathbb E_{\mathbb P}g_i\le m_i.
$$
这给出[二次上界 (4)](probe-tilt.md#不用系数比的上界)中移位项的一种比较。例如若在带内有
$$
       \left(\sum_j\Lambda_j T_{ij}^+\right)^2
                     \le C\sum_j\phi_j A_{ij}
$$
或其关于 $\mathbb P$ 的平均版本，并取 $g_i\le1$ 的截断，则二次上界已受 $C' m_i$ 控制。该比较仍需证明。左侧是至多两步上邻的最大值，右侧的 $T$ 则在按后缀随机增加的次数上读出，不能只按两处次数的大小将后者替换为前者。
