# 两类应力只看离散散度的旋度

**条件推导，待复核。** 三维 $\beta_\chi$ 自由 XY，给定非零全格距共形磁场、$1/2<\Delta<1$、$B>0$、标准柱曲率和匹配单环。沿用[固定模板](dilation.md)的 $U_{ij},w_D,w_F$ 和中心格差 $\nabla$。记
$$
 D_j=\nabla_j U_{jj},\qquad F_j=\sum_{i\ne j}\nabla_i U_{ij},\qquad
               L=\nabla\times D,\quad M=\nabla\times F .
$$
第一式不求和。若存在 $c>0,\eta>0$，使
$$
                         m_n(L+c M)=O(n^{-5-\eta}),                  \tag{1}
$$
则 $w_D,w_F$ 各自趋于正常数，$w_D/w_F\to c$。比起[直接读散度](dilation.md)，此处精确消去任意迹项的贡献。因为格差交换，不论其格上变化多快，加入 $U_{ij}$ 的 $\delta_{ij} f$ 都不会改变 $L,M$。使用时仍将真模板取为无迹。

## 一条非零的校准

令 $H_j=\partial_j T_{jj}$，不求和，$T$ 为标准应力。写 $C=\operatorname{curl} H$。在互离核和位置差商上
$$
                 \frac{n^5L}{w_D(n)}\longrightarrow-C,\qquad
                 \frac{n^5M}{w_F(n)}\longrightarrow C .              \tag{2}
$$
这是[模板投影](../stress/ratio.md)及 $\partial_i T_{ij}=0$。令 $x=(1,2,0)$，取固定充分大整数 $K$，则
$$
 c_0=\frac{[-C_3(x)\Phi^1(0)\Phi^1(K e_1)]}
                  {\langle\Phi^1(0)\Phi^1(K e_1)\rangle}\ne0.
$$
在 $K\to\infty$ 时，按[应力三点式](dilation.md#单磁系数如何读出通量)，对
$(x_j^2/|x|^5-1/(3|x|^3))$ 先取第 $j$ 个方向的一阶导数，再取旋度第三分量，得
$$
                  35 x_1x_2(x_2^2-x_1^2)|x|^{-9} .
$$
还应乘 $3\Delta/(8\pi)$。于是对任一原格轴向量 $J$ 记
$$
      b_n(J)=\frac{n^5}{c_0}
             \frac{E[J_3(0)s^1_{-nx}s^1_{n(K e_1-x)}]}
                  {E[s^1_{-nx}s^1_{n(K e_1-x)}]} .
$$
有 $b_n(L)\sim w_D(n),\ b_n(M)\sim-w_F(n)$。定义
$$
                 c_n=-b_n(L)/b_n(M),\qquad Z_n=L+c_n M
$$
用于足够大 $n$，所以 $c_n\sim w_D(n)/w_F(n)$。

## 平移通量取无散度的截断

令 $\chi$ 在单位球内为一，在二倍球外为零，光滑径向。对每个坐标向量 $e_j$ 设
$$
  \Psi_{r,j}(x)=\tfrac12(e_j\times x)\chi(x/r),\qquad
              v_{r,j}=\nabla\times\Psi_{r,j}.
$$
则 $v_{r,j}=e_j$ 在 $|x|<r-1$，且处处 $\nabla\cdot v_{r,j}=0$。取矩阵 $U^c$ 在对角线上为 $U$、非对角线上为 $c U$。定义
$$
  \begin{aligned}
   P_r(c)
     &=\lambda^\partial\!\left(
             \left(\sum_{x,i,k}\nabla_i v_{r,j,k}(x)
                                  U^c_{ik}(x)s_0\right)_j\right)\\
     &=-\lambda^\partial\!\left(
             \left(\sum_x\Psi_{r,j}(x)\cdot(L+cM)(x)s_0\right)_j\right).
  \end{aligned}                                                      \tag{3}
$$
这里 $\lambda^\partial$ 是[极向量的远磁腿系数](dipole.md)。第一行只读壳上的应力，第二行由格上两次分部积分给出。

若 $c=c(r)$ 有 $c\,w_F(r)/w_D(r)\to1$，则
$$
                             P_r(c)/w_D(r)\longrightarrow-1 .        \tag{4}
$$
确实，第一行的磁向量在 $C_1r$ 处的预测至多 $C w_D(r)z(r)/r$，$z(r)^2=E[s^1_0s^1_{re_1}]$，由分离预测、壳上系数 $O(1/r)$ 和[三次预测](../stress/ratio.md)即得。因此可如[平移通量的固定距离计算](translation.md#固定距离的计算)，先把系数换成 $Kr$ 处的磁腿比，归一误差 $O(K^{-\zeta})$，再在固定 $K$ 过极限。两类权已相同，连续积分给 $-T$ 在一枚磁腿上的平移通量，正是负的平移微分。具体地，速度趋于 $\operatorname{curl}(\chi(y)e_j\times y/2)$，它与 $\chi(y)e_j$ 之差支在不碰磁点的壳上，和 $T$ 的梯度配对之差由守恒为零。原通量的系数是 $-1$，即得 (4)。

若 (1) 成立，单测 $b_n(L+cM)$ 已给 $c\,w_F(n)/w_D(n)\to1$。而在 (3) 第二行只测 $\Psi_{2r,j}-\Psi_{r,j}$，费用为 $O(r)$，位置远离磁腿。故由 (1) 及分离预测可得相应向量在 $C_2r$ 的预测上界 $O(r^{-1-\eta}z(r))$，进而
$$
                         |P_{2r}(c)-P_r(c)|\le C r^{-\eta}.
$$
所以二幂上的 $P_r$ 有极限，误差为 $O(r^{-\eta})$。极限不可能为零，因为 (4) 和 $w_D$ 的慢变给任意小负幂下界。由慢变的固定比例一致性补齐所有 $r$，证明 (1) 后的断言。

## 若两份慢变未收敛

若 $w_D,w_F$ 未能各自收敛到正常数，则存在一条二幂 $n\to\infty$ 使
$$
     d_n=n^5m_{n/128}(Z_n)>0,\qquad
     \epsilon_n=d_n/w_D(n)\longrightarrow0,\qquad
              1/\epsilon_n=n^{o(1)},\qquad W_n=n^5 Z_n/d_n .
$$
可取共同分离极限 $W\ne0$，为内部单态、立方轴向量，满足
$$
 \boxed{\begin{gathered}
       \limsup_n m_{\lfloor b n\rfloor}(W_n)\le C b^{-5}
                                        \qquad(0<b<\infty),\\
       \partial_j W_j=0,\qquad
                   [W_3(x)\Phi^1(0)\Phi^1(K e_1)]=0 .
 \end{gathered}}                                                     \tag{5}
$$
此处微分为实际位置微分，$x,K$ 为校准取值。其磁词径向投影恰在五能级，容许为零。另对所有 $b>0$ 有
$$
                  (c_{[bn]}-c_n)\,w_F([bn])/d_n\longrightarrow0.     \tag{6}
$$

给出取列细节。与[相消散度的预测](residue.md#差商的先验界)相同，在一张镜面留出一半间隔，对两次差商支付 $C/r^2$，在[单镜传递 (11)](../screen/crossbox.md#任意幂的传递)取指数七。这样 $m_n(L)\le C n^{-5}w_D(n)$，$M$ 用 $w_F$。由 (2) 使归一相消组合的反射平方趋零，同一传递给 $\epsilon_n\to0$。用 $b_{2n}(Z_n)$ 得
$$
                |c_{2n}-c_n|\,w_F(2n)\le C d_n .
$$
若 $d_n$ 按某个正幂下降，则二幂上的 $c_n$ 以幂次速度收敛，其极限为正由慢变比值得出，代回并以邻近二幂上盖即有 (1)。

故按[双向纪录](exact.md#在过去和未来同时选峰)可取 $\rho_n\downarrow0$，使对一切起点以上的二幂 $m$，
$$
               d_m/d_n\le \max(m/n,n/m)^{\rho_n}.
$$
这也给 $1/\epsilon_n$ 的次幂以下上界。对 $b=2^j$ 沿 $|j|$ 步用刚才的相邻估计，有
$$
        \limsup_n m_{bn/128}(W_n)\le C(1+|j|) b^{-5}.
$$
因而可按任意严格大于五的次数取共同极限，由 $m_{n/128}(W_n)=1$ 及[单镜传递](../screen/crossbox.md)知它非零。旋度的离散散度恒为零，传给分离差商极限得 (5) 的微分式。

[磁词谱带](../stress/energy.md#谱截断)先给可见能量至多五。按上面带对数的界，将所有外磁点同时移至尺度 $b\to\infty$ 并按自身维数归一，配对至多为 $C b^{-5}(1+\log b)$。有限维能带上的有限幂和因而只留下五能级。校准式在每个固定倍率下都为零，故对 $m=[bn]$ 有 $b_m(Z_n)/d_n\to0$，即 (6)。回到 $Z_n=Z_m+(c_n-c_m)M$ 的比较，固定二幂倍率下代价不再带 $1+|j|$，再填入邻近半径得到 (5)。
