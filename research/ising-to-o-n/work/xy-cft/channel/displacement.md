# 包围外部下的位置信息保留严格超过一次的距离幂

**条件定理，研究推导待复核。** 三维临界自由 XY，假设[标准柱曲率](../../os/vector/twist.md)一致有界。以[整张真盒的位移](spacing.md)的 $P_x=\mathcal L(X_x,Y)$ 记联合律，$\rho=r/R$，$d=1/2+\epsilon<1$ 如[完整外部的互信息幂](../entropy/floor.md)。对每个固定 $0<\alpha<2d$ 有
$$
  \boxed{\begin{aligned}
     H^2(P_x,P_y)&\le C_\alpha \rho^\alpha |x-y|^2/R^2,\\
     I(J:Z)&\le C_\alpha \rho^\alpha l^2/R^2 .
  \end{aligned}}                                                     \tag{1}
$$
这里 $H^2$ 是平方根差的积分平方范数。$J$ 是支撑直径至多 $l$ 的独立整数位移先验，给定 $J=j$ 后读取的 $Z$ 服从 $P_j$。各位移都限在 $Q_{\lfloor R/16\rfloor}$。假设 $R\ge C_0 r$。可再施加任何不读取位移的同一随机通道。取 $1<\alpha<2d$，所得幂严格超过一；与[半空间上的位置信息](../entropy/step.md)相比，此处外部闭合包围，指数留有任意小余量。

## 概率序列的插值

先证一个一般估计。给一段整数指标上的概率密度 $u_j$，$|j|\le cR$，取同一底测度。另取一个密度 $v$。假定
$$
       \|\sqrt{u_j}-\sqrt v\|_2^2\le D,\qquad
       \|\Delta^b u_j\|_1\le C_b R^{-b}\quad(b=k,k+1)
$$
于所列格点及可用差分上，$k\ge3$ 固定。若 $R^{-k}\le D\le 2$，则
$$
       \boxed{\qquad
         \|\sqrt{u_1}-\sqrt{u_0}\|_2^2
                         \le C'_k R^{-2}D^{1-2/k}.
              \qquad}                                                \tag{2}
$$
仅需 $R$ 足够大，常数可依赖 $c$。这个估计也适用于把原始资料任意降级后的序列。

取整数 $h\asymp_{c,k} R D^{1/k}$，$h\ge1$，使 $kh+k<cR$。若 $R D^{1/k}$ 仅有固定大小，直接用两份距离的三角不等式即可。逐个记录值记
$$
 \begin{aligned}
    A&=\max_{-1\le i\le k-2}|\sqrt{u_{ih}}-\sqrt{u_0}|,\qquad
    B=\max_{-1\le i\le k-2}|u_{ih}-u_0|,\\
    M&=\max_{|j|\le kh}|\Delta^k u_j|,\qquad
    D_1=|u_1-u_0|,\qquad
    D_2=\max_{-h\le j\le h}|\Delta^2 u_j|.
 \end{aligned}
$$
只取范围内格点。对 $b=1,2$ 有
$$
              h^b D_b\le C_k(B+h^k M).                              \tag{3}
$$
确实在 $-h$ 以向前差分做 $k-1$ 阶离散 Taylor 多项式 $P$。对 $u-P$ 的 $b\le2$ 阶格差反复求和，在 $[-h,(k-1)h+1]$ 上至多 $C_k h^{k-b}M$。用 $k$ 个节点 $ih$ 上 $P-u_0$ 的值恢复多项式，缩放 $h$ 后位置固定，故其相应差分至多 $C_k h^{-b}(B+h^k M)$，得 (3)。

由 $B\le A^2+2\sqrt{u_0}A$ 分两种情况。若 $A^2+h^k M\ge u_0$，则[非负格列的平方根估计](position.md#平方根的一阶差分)给
$$
     |\sqrt{u_1}-\sqrt{u_0}|^2
                   \le C(D_2+u_0/h^2)
                   \le C_k h^{-2}(A^2+h^k M).
$$
若 $A^2+h^k M<u_0$，直接按 $D_1^2/u_0$ 上盖，用 (3) 仍得同一式。最后 $\int A^2\le C_k D$，由 $k+1$ 阶差分的一阶界作望远镜得 $\int M\le C_k R^{-k}$。积分再代入 $h$ 即证 (2)。

## 应用到完整闭壳

将 $x$ 附近沿任一坐标的单步位移联合密度作为 $u_j$，用两端真实边缘的独立乘积为共同底测度，$v=1$。由[完整外部的 Hellinger 界](../entropy/floor.md#沿完整层传递一份删边权)及向下处理，可取
$$
                D=\min(2,C\rho^{2d}\log(e/\rho)).
$$
中间各位置仍可先用以该位置为心的半径 $\lfloor R/2\rfloor$ 的完整外部。格差上界直接来自[全阶位移 (1)](spacing.md)，常数不随 $\rho$ 变化。取 $k$ 足够大使 $2d(1-2/k)>\alpha$，则 $D\ge R^{-k}$ 而 $D^{1-2/k}\le C_\alpha\rho^\alpha$。一步用 (2)，多步用二阶空间的三角不等式，得到 (1) 首行。任意先验下的第二行由[二进分割](position.md#任意先验下的位置信息)得到。
