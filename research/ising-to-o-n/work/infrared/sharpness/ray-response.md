# 任意同向场射线上的横向与纵向响应矩阵

取整数 $N\ge2$，有限铁磁单位球面图。非负非零实列 $u$ 给出场 $\sqrt t\,e\cdot S_u$，其中 $t\ge0,\ S_v=\sum_i v_i\sigma_i$，$e$ 为单位向量。以下所有实测试列均支于 $u>0$。取任意与 $e$ 垂直的单位方向 $f$，写
$$
 \begin{aligned}
   K_t[v,w]&=\operatorname{Cov}_t(f\cdot S_v,f\cdot S_w),\\
   L_t[v,w]&=\operatorname{Cov}_t(e\cdot S_v,e\cdot S_w),\\
   R_t&=L_t+(N-1)K_t,\qquad
   \mathcal H=-\tfrac12\partial_t K_t,\quad
   \mathcal L=-\tfrac12\partial_t L_t .
 \end{aligned}
$$
$t$ 导数沿同一条射线取，零场时取解析延拓。以单个参数的方括号表示对应二次型。再设
$$
   d(v)=\mathcal H[u,v],\qquad
   d_*(v)=\mathcal H[u,v]+\frac t2\,\partial_t\mathcal H[u,v],
       \quad
   D[v]=d(v^2/u),\quad E[v]=\frac{d(v)^2}{d(u)},\quad
                         E_*[v]=\frac{d_*(v)^2}{d_*(u)}.
$$
这里 $v^2/u$ 逐坐标计算，在支撑以外取零。

**定理。** $d,d_*$ 在非负列上非负，$d(u),d_*(u)>0$。有
$$
 \boxed{\begin{aligned}
     4E[v]-3D[v]&\le\mathcal H[v]\le 3D[v]-2E[v],\\
     2E[v]+4E_*[v]-3D[v]&\le\mathcal L[v]\le 3D[v],\\
     4(N-1)E[v]+4E_*[v]-(3N-2)D[v]&\le -\tfrac12\partial_t R_t[v].
 \end{aligned}}                                                       \tag{1}
$$
若两列 $v,w$ 均非负，且分别在 $u>0$ 上满足正的逐点比值界
$$
   0<m_v\le v_i/u_i\le M_v,\qquad
   0<m_w\le w_i/u_i\le M_w,\qquad
                 \delta_v=\frac{(M_v-m_v)^2}{4 m_v M_v},
$$
$\delta_w$ 同样定义，则
$$
     \boxed{\quad
      \mathcal H[v,w]\ge
       (1-3\sqrt{\delta_v\delta_w})\,\frac{d(v)d(w)}{d(u)} .
       \quad}                                                           \tag{2}
$$
特别地有以下推论。

* 若 $M_v/m_v\le3$，则 $K_t[v]$ 在所有 $t\ge0$ 上不增。比值严格小于三时严格递减。
* 若 $N\ge3$ 且 $M_v/m_v\le2$，则有严格正的迹方差下界
$$
             -\tfrac12\partial_t R_t[v]
                      \ge [N-2-(3N-2)\delta_v]E[v]>0 .               \tag{3}
$$

这些都是任意图上的估计，不要求场支撑的直径或点数有界。它们未给出所有单点横向核对第三点场的逐项单调性。[改变一个端点的场](pair-response.md#横向核对端点场的响应)有另一个直接证明。

## 有限标记模型

先用[反演两种荷源](root-prefix.md#齐次反演)的高斯多项式。记号 $P,\Phi,s_\nu,b_\nu,q_{\nu i},\Lambda_k,H(x),C(x),J(x)$ 均按该文，特别场方向已归一到 $\mathbf1$。把外场测试向量写为 $V$，按未重权高斯协方差所给的平移坐标计。令
$$
 \begin{gathered}
   u_\nu=(s_\nu+t)^{-1},\quad
   \delta_k^{(j)}=u_k^j-u_{k+1}^j,\qquad
   B_j=\sum_\nu b_\nu^2 u_\nu^j,\qquad
   D_j=\sum_{\nu,i} q_{\nu i} V_i^2 u_\nu^j,\\
    P_j=\sum_{k<n}\delta_k^{(j)}(\Lambda_k)_{11},\quad
    C_j=\sum_{k<n}\delta_k^{(j)}(\Lambda_k)_{12},\quad
    J_j=\sum_{k<n}\delta_k^{(j)}(\Lambda_k)_{22}.
 \end{gathered}
$$
$P_j,C_j,J_j$ 均为 $V$ 的二次型。此处 $u_\nu$ 是按极点编号的标量，与原图按格点编号的场向量 $u$ 区分。

直接把[根的 Hessian 恒等式](root-prefix.md#三个阶次的比较)在 $x=t$ 处展开，得
$$
 \begin{aligned}
     H(-t)[V]&=B_2+P_1,\qquad
     \partial_t H(-t)[V]=-2B_3-P_2,\\
     -\partial_t C(-t)[V]&=2B_2-2t B_3+C_2,\\
     J''(t)/2 &=3B_2-6tB_3+3t^2B_4+J_3 .
 \end{aligned}
$$
仍有 $0\le P_1\le D_2-B_2$。上界用 $H(-t)$ 逐项非负，因 $\Phi$ 实稳定，且评价点是实点，行和仍为 $\sum_\nu q_{\nu i}u_\nu^2$。又
$$
                 J(t)=t^2 H(-t)[V]+\sum_i V_i^2-2tD_1 .
$$
因此
$$
       J_3=P_1-2tP_2+t^2P_3+2(D_2-B_2)-2t(D_3-B_3)
                                  \le 3(D_2-B_2).
$$
这里 $D_j\ge B_j$ 由 Jensen，且 $t^2P_3\le 2tP_2$，因为 $t u_\nu\le1$。同样 $0\le tP_2\le 2P_1$。由 $\Lambda_k$ 半正定及三个差商的 Cauchy 估计，
$$
       |C_2|\le(2/\sqrt3)\sqrt{P_1 J_3}\le2(D_2-B_2),\qquad
               |P_1-tP_2|\le D_2-B_2 .                               \tag{4}
$$

加场的高斯模型中，先完成平方。协方差中自由高斯的贡献不随 $t$ 改变，剩下的部分由[平移 Hessian](root-prefix.md#还原径向二次型)给出
$$
          K_t[V]=2(C(-t)[V]+t H(-t)[V])+\mathrm{const},\qquad
          L_t[V]=2(C(-t)[V]-t H(-t)[V])+\mathrm{const}.
$$
所以有精确式
$$
 \begin{aligned}
   \mathcal H[V]&=B_2+C_2-P_1+tP_2,\\
   \mathcal L[V]&=-B_2+4(B_2-tB_3)+C_2+P_1-tP_2 .
 \end{aligned}                                                       \tag{5}
$$
两个余项部分按 (4) 都至多 $3(D_2-B_2)$，也都至少 $-3(D_2-B_2)$。与 $\mathbf1$ 极化时余项为零，因为 $D_2-B_2$ 是非负方差之和，在常数向量上为零。于是
$$
           d(V)=\sum_\nu b_\nu u_\nu^2,\qquad
           d_*(V)=\sum_\nu b_\nu s_\nu u_\nu^3 .
$$
特别 $d(V^2)=D_2$，而
$$
    B_2\ge \frac{d(V)^2}{d(\mathbf1)},\qquad
    B_2-tB_3\ge\frac{d_*(V)^2}{d_*(\mathbf1)}
$$
均由 Cauchy 得到。代入 (5) 即为 (1)。重根时先作小扰动再取极限即可。

## 取极限与混合项

与[固定半径极限](root-prefix.md#固定半径极限)相同，有限标记图实际的场列及测试列先乘未重权高斯协方差 $B_*$，得到平移列 $U=B_*u,\ W=B_*v$，再按 $U$ 正对角归一化，故 $V=W/U$。先设 $u>0$。在高斯计算后，$V^2$ 代表的原测试列是
$B_*^{-1}[(B_*v)^2/(B_*u)]$，在 $B_*=(2L I-J)^{-1}$ 时趋向 $v^2/u$。先在固定标记数下作克隆极限，再用独立 Gamma 律的集中取固定半径极限。位于紧集上的实场因子及任意固定次导数，可由正的常数乘 $\exp(C\sum |X_i|^2)$ 控制，故所需矩与导数同时收敛。$t=0$ 处用关于 $\sqrt t$ 的偶解析展开计算。$u$ 可以有零坐标时再按 $u+\epsilon\mathbf1$ 取极限。$d,d_*$ 的非负性随之成立。

为核对正分母，在球面图取单方向矩母函数 $\langle e^{z e\cdot S_u}\rangle$。由[平方根乘积的论证](root-prefix.md#固定半径极限)写为
$\prod_\nu(1+z^2/s_\nu)$，其中 $s_\nu>0,\ \sum_\nu s_\nu^{-1}<\infty$，且至少有一个因子。整体旋转给
$K_t[u]=2\sum_\nu(s_\nu+t)^{-1}$，所以
$$
              d(u)=\sum_\nu (s_\nu+t)^{-2}>0,\qquad
              d_*(u)=\sum_\nu s_\nu(s_\nu+t)^{-3}>0.
$$
因而 (1) 的极限合法。

最后，(1) 给出
$$
       -3(D-E)\preceq\mathcal H-E\preceq3(D-E).
$$
按 $D-E$ 的半范数极化，得
$$
  |\mathcal H[v,w]-d(v)d(w)/d(u)|
      \le3\sqrt{(D[v]-E[v])(D[w]-E[w])}.
$$
以权 $u_i d(e_i)/d(u)$ 对 $v_i/u_i$ 作二阶矩与均值平方的区间比较，即 $D[v]\le(1+\delta_v)E[v]$，对 $w$ 同理，这就给出 (2)。另将同一个比较代入 (1) 第三式并舍去 $4E_*[v]$ 得 (3)。在 $M_v/m_v\le2$ 时 $\delta_v\le1/8$，故 (3) 的系数至少为 $(5N-14)/8>0$。
