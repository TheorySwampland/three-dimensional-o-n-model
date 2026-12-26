# 三个轴向动量消去四次接触，离点流仍受控

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b\le\beta_\chi$。记 $K$ 为真空整数净流的完整协方差，$x(t)=2-2\cos t,\ x_R=x(1/R)$。取[一根轴的 Stieltjes 式](../current/difference.md)，
$$
          k_b(t)=\widehat K_{00}(0,t,0)
                      =\int\frac{x(t)}{x(t)+\lambda}\,d\sigma_b(\lambda),
         \qquad
          D_s(R)=\int\left(\frac{x_R}{x_R+\lambda}\right)^s d\sigma_b(\lambda),
          \quad d_s(R)=D_s(R)+x_R^s .
$$
则对每个固定 $1\le s<4$ 及 $R\ge1$ 有
$$
       \boxed{\quad
          R^3\sup_{|y|_\infty\ge R,\ i,j}|K_{ij}(y)|
                                     \le C_s d_s(R).
       \quad}                                                              \tag{1}
$$
每个固定阶离散差分另得相应的 $R^{-1}$ 幂。未假设任何柱界、真空流矩或磁标度。$s\le2$ 已由[两动量式 (2)](../current/difference.md#结论)给出。$s=3$ 的实际检验只须以 $x_j=x(j/R)$、$1\le j\le3$，取
$$
      x_R^3\sum_{j=1}^3
               \frac{k_b(j/R)/x_j}{\prod_{l\ne j}(x_j-x_l)}
        = \int\frac{x_R^3}{\prod_{j=1}^3(x_j+\lambda)}
                                      \,d\sigma_b(\lambda)
        \asymp D_3(R).
$$
这是二阶差商。$k_b$ 中任意 $c_1 x+c_2 x^2$ 在左侧消失。

## 选择反设尺度

只证 $2<s<4$。记 $N(l)=K_{00}(le_0)$，$U(l)=-K_{11}(le_0)$。照[两动量式的选尺度](../current/difference.md#反设后的选尺度)，若 (1) 失败，则可在各温度另选整数 $L\to\infty$ 和 $a>0$，满足
$$
       L^3 N(L)\ge a/2,\qquad d_s(L)/a\to0,\qquad
           l^3 N(l)\le C_s a\max(1,(L/l)^{2s}).
                                                                            \tag{2}
$$
具体用 $b_R(l)=\max(1,(R/l)^{2s})d_s(R)$，仍有 $d_s(l)\le C_s b_R(l)$。取 $W=\sup_l l^3 N(l)/b_R(l)$ 的半极值位置 $L$ 和 $a=W b_R(L)$，$W$ 沿反设趋于无穷。因 $d_s(R)\ge x_R^s$，有 $aL^{2s}\to\infty$，固定有限距离不可能达到半极值。各分量和差分用同页所用的[两种方向比较](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)、中面反射与谱锥传递。

离点再取共同极限
$$
                 C_{ij}(X)=-\lim L^3 K_{ij}(\lfloor LX\rfloor)/a .
$$
实对称、无散度、立方对称、坐标和面对角反射正性同[前页的紧性步骤](../current/difference.md#反设后的选尺度)。取负号后为实际角流，$-C_{00}(e_0)\ge1/2$。由 (2)，其增长至多 $C(|X|^{-3-2s}+|X|^{-3})$，指数严格小于十一。坐标图联合谱由格点转移取限，先在每个固定正时间留一半余隙，其上正迹由两种轴值上界控制。各固定有限能带的动量支撑由[低能锥](../thermal/cone.md)趋于 $E\ge|k|$，再向零时间撤去间隙。由[穿过同一张键面的折叠](../shell/oblique.md#穿过同一张键面)，$C_{ii}(X)\ge0$ 于 $X_i=0$。这一折叠符号直接在对称自由盒成立，未用该页的周期前提。

按[切向整层 (4)](../current/difference.md#一层只漏掉库仑项)，$n=\lfloor tL\rfloor$ 时有
$$
       -\sum_{y\in\mathbb Z^2}K_{11}(n,y)
        =\int \tanh(E/2)e^{-nE}\,d\sigma_b(\lambda)
              \le C_{s,t} L^{-1}D_s(L),
             \qquad \lambda=4\sinh^2(E/2).
$$
核比较只须用 $e^{-nE}$ 吸收 $(1+L^2\lambda)^s LE$，$t>0$ 固定而 $L$ 充分大。乘 $L/a$，由 (2) 和远端三次界即得
$\int C_{11}(t,y)\,d^2 y=0$。故[八次项排除](octave.md)适用，$C_{00}=-c\,\partial_0^2|X|^{-1}$，$c\ge1/4$。

## 两根轴消去最后一项

取实偶 $\varphi\in C_c^\infty(\mathbb R\setminus\{0\})$，积分一，二至十二的每个正偶次矩为零。令 $\psi(u)=\int\varphi(p)e^{ipu}dp$。按[两根轴 (7)–(8)](../current/difference.md#两根轴排除库仑项)，
$$
      \frac1a\int\varphi(p) k_b(p/L)\,dp
        =\frac1a\sum_z K_{00}(z)
                       \big(\psi(z_1/L)-\psi(z_0/L)\big)
                \longrightarrow 4\pi c .
$$
确实纵向乘子为零，括号在零处十四阶消失，足以支付 $3+2s$ 的短距幂，远处用同页的逐壳上界。末项按球面角的对数积分得到。

另一方面，$x=x(p/L)/x_L$ 在 $\varphi$ 支撑上属于固定正紧段。逐 $\lambda$ 将 $(x+\lambda/x_L)^{-1}$ 在 $x=1,2,3$ 作二次插值，余项为
$$
               \frac{-\prod_{j=1}^3(x-j)}
                          {(x+\lambda/x_L)\prod_{j=1}^3(j+\lambda/x_L)} .
$$
乘 $x$ 后积分，得到 $k_b(p/L)$ 在该段上等于 $x$ 的一至三次线性组合加 $O_\varphi(D_4(L))$。系数一致有界，由 $k_b$ 有界。$D_4(L)\le D_s(L)=o(a)$。三个多项式项对 $\varphi$ 积分均为 $O(L^{-8})$，因为分母最坏为 $x_L^3$，分子由消矩从十四阶开始。由 $aL^{2s}\to\infty$，整式除以 $a$ 后趋于零，矛盾。得 (1)。

## 无序侧的各阶下界

对每个固定 $1\le s<4$、充分小的 $m=m_{\rm ax}(b)>0$，有
$$
         \boxed{\quad
                D_s(R)\ge c_s\,m(1+(mR)^2)^{-s}
                                        \qquad (R\ge1).
                 \quad}                                                   \tag{3}
$$
若 $R=1/m$ 上 $R D_s(R)\to0$，(1) 给每个固定 $t>0$ 处 $R^4 N(\lfloor Rt\rfloor)\to0$，且 $1\le l\le R$ 时 $R^4 N(l)\le C_s(R/l)^{3+2s}$。这违反[正质量处的真空流阈值](front.md#结论)，同[全频下界](floor.md#在一条轴上只用正质量)的反证。对其余 $R$ 直接比较正 Stieltjes 核。令 $R\to\infty$ 得
$$
                 \int\lambda^{-s}\,d\sigma_b(\lambda)
                                \ge c_s m^{1-2s}.
$$
特别是 $s=3$ 时，$k_b$ 作为 $x$ 的函数，其三阶 Taylor 系数至少为 $c m^{-5}$。固定正质量时系数确切有限，因[原格偶隙](../mass/threshold.md#谱的下限)和上述切向整层式将非零 $\lambda$ 的支撑限制到 $4\sinh^2(m)$ 以上，零原子由指数衰减和守恒排除。这些下界在 $mR\to0$ 时尚未给出 $s>1$ 的统一 $c/R$ 下界，因跨温度比较只能直接用于完整的 $k_b$。
