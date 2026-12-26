# 正纵场中平行磁通管的对数费用与相互作用

**研究推导，待复核。** 临界三维最近邻 XY，假设标准柱曲率一致有界。取 $h=H_s$，在所用半径有
$$
        X_{\lfloor\delta s\rfloor}\le(1-\eta)X_s,\qquad
                     L_s\le C,\qquad 0<\delta,\eta<1 ,
$$
这里 $L_s$ 是[线测试代价](chord.md)。可取相应的超一次增长纪录，也可用非零全格距磁极限。$s\to\infty$ 且
$$
         N=L/s\to\infty,\qquad \log\log(3+s)=o(\log N).
$$
例如 $L\ge s^{1+\epsilon}$ 即可。由[正场刚度](helical.md)及[真实横色指数质量](chord.md)，$\rho(h)\asymp s^{-1}$、$m_T(h)\gtrsim1/(s\log(2+s))$。

## 测试与结论

写横坐标 $y\in\mathbb R^2$，轴坐标 $z\in\mathbb R$，$J(y_1,y_2)=(-y_2,y_1)$。取固定光滑截断函数 $f(r)=0$ 于 $r\le1$，$f(r)=1$ 于 $r\ge2$，$g(r)=1$ 于 $r\le2$，$g(r)=0$ 于 $r\ge3$，$0\le f,g\le1$。令 $v$ 为实光滑紧支函数。在 $|b_j|\le L$ 取固定数目 $k$ 个中心，允许随尺度移动及重合，通量参数 $\gamma_j$ 在固定紧集中。取三维向量场
$$
   U(y,z)=v(z/L)g(|y|/L)
       \sum_{j=1}^k\gamma_j f(|y-b_j|/s)
                         \left(\frac{J(y-b_j)}{|y-b_j|^2},0\right).
$$
普通边相位表 $A$ 取正向键线积分。孤立一根管在横切圈上的环量为 $2\pi\gamma_j v(z/L)$，只要圈已绕过其过渡区而未进入外截断区。这里是具有宽度 $O(s)$ 的外加联络，未把管心挤到单个格面。

沿用[局部二次压强](cell.md)的 $P,D,V$。写 $d_{ij}=\max(s,|b_i-b_j|)$，包括 $d_{ii}=s$。有
$$
 \boxed{\begin{aligned}
        P(A),\quad D(A),\quad V(A)/2
               &=\pi \rho(h)L\|v\|_2^2
                  \sum_{i,j=1}^k\gamma_i\gamma_j
                                \log(L/d_{ij})\\
               &\qquad+o\big(\rho(h)L\log N\big).
 \end{aligned}}                                                     \tag{1}
$$
这里 $P$ 是实净流增压，$D$ 是实边相位的负对数配分比。误差一致于上述位置及通量参数，允许 $\log(L/d_{ij})$ 在外侧为有界负数。尤其一对 $\gamma,-\gamma$，$d_{12}/s=N^{\alpha+o(1)}$，$0<\alpha\le1$ 时，三份量除以 $\rho(h)L\log N$ 都趋于
$$
                         2\pi\alpha\gamma^2\|v\|_2^2 .
$$
若主项退化，(1) 只控制原误差尺度。更换任意一份固定的光滑管心轮廓不改变首项。

## 先移出各管心

记 $\ell=\log(2+s)$，取 $W=s\ell^3$，把 $U$ 中每一枚 $f(|y-b_j|/s)$ 改为 $f(|y-b_j|/W)$ 得 $\bar U$，相应格点表记为 $\bar A$。对任一固定实 $t$ 有
$$
                 P(t(A-\bar A))\le C_t (L/s)(1+\log\ell).           \tag{2}
$$
只需逐根计算再作有限次 Hölder。将其支撑以边长 $s$ 的格块覆盖，用固定次数分色与平滑单位分解。在距中心为 $r$ 的块上，差表的幅度及两阶尺度 $s$ 差分至多 $C/(s+r)$。按[自然强度的局部指数矩](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md)，该块代价至多 $C_t s^2/(s+r)^2$，因为把邻壁钉正以后仍可用同一局部有场估计。每色按[同色块的钉扎](polarization.md#上界)使各块独立，再按颜色作 Hölder。对每根管只需 $r\le 3W$，每个二进档贡献至多 $C_t L/s$，得到 (2)。这一步保留了管心附近的格点尺度正场，未对它们使用裸的逐键平方界。

## 外部涂抹

取 $R$ 为与 $s\ell^2$ 同阶的二幂。按[中间尺度的比较 (2)](cell.md#一般充分条件)，有
$$
          Rm_T(h)\to\infty,\qquad \frac{S_R}{R\rho(h)}\to0,\qquad
                               R/W\to0 .
$$
在每个边长 $R$ 的不交立方块 $Q$ 取中心 $x_Q=(y_Q,z_Q)$，以 $v_Q=\bar U(x_Q)$ 为常向量。按格边始点取块得到常数表 $A^0$。定义
$$
          a_Q=\sum_{j=1}^k (W+|y_Q-b_j|)^{-1}
$$
于支撑及其 $2R$ 邻域，其他块令其为零。各块中 $|\bar U|\le C a_Q$、$|\nabla\bar U|\le C a_Q/W$，且
$$
            \sum_Q R^3 a_Q^2\le C L\log N,\qquad
                         \max_Q R a_Q=o(1).                        \tag{3}
$$
首式由有限根的平方和上界及横面径向积分，第二式由 $R/W\to0$。

在各块的自由与钉壁比较中，误差至多为 $o(1) R^3\rho(h)|v_Q|^2$，系数对所有块相同，因为[比较所需的角振幅](cell.md#从相同的内核给上下界)由 $\max_Q R a_Q$ 控制。对跨块边使用相同的逐块界，得到
$$
       D(A^0),\quad P(A^0)
             = \tfrac12\rho(h)\sum_Q R^3 |v_Q|^2
                         +o(\rho(h)L\log N).
$$
式子同样对任意固定实倍数成立。再用[逐级常数近似](cell.md#缓变的普通边与磁场)处理 $\bar A-A^0$。确实在每个 $Q$ 上系数差至多为 $C R a_Q/W$，内部一阶格差至多 $C a_Q/W$。第 $l$ 级的增量有 $C l a_Q/W$ 的界，每块 $Q$ 含 $(R/l)^3$ 个这样的子块。该文最后一式对 $Q$ 求和，任一固定实倍数的压强至多为
$$
                C_t (R/W)^2\big[\rho(h)+S_R/R\big]
                                \sum_Q R^3 a_Q^2
                     =o(\rho(h)L\log N) .
$$
同样，$\sum_Q R^3 |v_Q|^2$ 与 $\int|\bar U|^2$ 相差至多 $C(R/W)L\log N$。

由 (2)、(3) 及双定向二次下界，$V(A-A^0)=o(\rho(h)L\log N)$。所以用[实角代价的平方根比较](polarization.md#平行波与低频)即可恢复 $D(A)$。对 $P(A)$ 的上界先用固定小的 $\lambda>0$ 分给误差，其余部分按 $P(A^0/(1-\lambda))$ 估计。先送 $s,L$ 再送 $\lambda\downarrow0$，因主项有 $O(\rho(h)L\log N)$ 的统一上界，故在原误差内同样恢复。再用 $D\le V/2\le P$，三者主项都是 $\rho(h)\int|\bar U|^2/2$。

## 横向积分

取 $H'_W(r)=f(r/W)/r$，在 $r\ge2W$ 处归一化为 $H_W(r)=\log(r/L)$。令 $H_j(y)=H_W(|y-b_j|)$，$g_L(y)=g(|y|/L)$。于是
$$
 \int_{\mathbb R^2}g_L^2\nabla H_i\cdot\nabla H_j
      =-\int_{\mathbb R^2}g_L^2 H_i\Delta H_j
                    -\int_{\mathbb R^2} H_i\nabla g_L^2\cdot\nabla H_j .
$$
第二项为 $O(1)$，因外环上 $H_i$ 有界，两枚梯度各为 $O(1/L)$。$\Delta H_j$ 支于以 $b_j$ 为心、半径 $W$ 到 $2W$ 的环上，积分为 $2\pi$，绝对积分一致有界。在该环上 $g_L=1$，
$$
                H_i(y)=\log\big(\max(W,|b_i-b_j|)/L\big)+O(1)
$$
一致成立，即使两个管心重合。因 $J$ 保持点积，伸缩轴向积分后得
$$
      \int|\bar U|^2
        =2\pi L\|v\|_2^2\sum_{i,j}\gamma_i\gamma_j
                   \log\frac{L}{\max(W,|b_i-b_j|)} +O(L).
$$
把 $W$ 换回 $s$，代价 $O(L\log\ell)=o(L\log N)$。证得 (1)。
