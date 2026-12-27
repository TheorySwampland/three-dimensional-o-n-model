# 三次点对的远壁系数由单位正三角形给出

**研究推导，待复核。** 接[特殊共形壳在高带点对上的传递](enlarge.md)及[固定距离三点 (4)](shape.md#三枚三次标量腿)。此处 $V_3$ 含全部物理三次标签，$S$ 为实对称部分。矩阵 $\beta=\operatorname{sym}\mathfrak B_3(Z_t^0)|_S$，$\beta_i$ 表在三线性型的第 $i$ 个槽代入。仍用 $g_0$ 表[实际两点的归一函数 (3)](shape.md#固定半径上的-ward-式)，$\mathcal T_0$ 为单位正三角形的对称三点读数。$g_0(\beta_3)$ 只在末槽作用。

## 结论

取 $y=\rho n$，$n$ 为单位向量，$\rho$ 在原先固定小半径的正紧段中。记 $\lambda_t=P_S\lambda_{3,t}$ 为[同一远壁的原格行](terminal.md#一张固定的远壁)。则对整个三线性型有
$$
 \boxed{\begin{aligned}
      &\langle g,\,\lambda_t
          \big(W_3(t) f\;\tau^*_{R y}W_3(t) w\big)\rangle\\
      &\qquad =
        g_0(\beta_3)^{-1}\,
            \rho^{-3-\beta_1-\beta_2+\beta_3}
                     \mathcal T_0(Z_t^0)(f,w,g)+O(a(t)).
 \end{aligned}}                                                       \tag{1}
$$
误差按三线性型范数读取，$f,w,g\in S$。右边的矩阵算子作用在 $\mathcal T_0$ 上然后取三份槽值。三份标签都可任取，并不局限于真实可达方向。所用 $\rho$ 可以是伸缩壳导数支持的整个固定环。没有令这份孔径随速度趋零。

先将左边内团改成两端为 $\pm y/2$ 的 $X(f,w)$，代价 $O(\omega)$，见[中心位移 (5)](terminal.md#三次标量行不计中心的有界位移)。由[插值的格差上盖](network.md#时刻和位置)，一次整体平移与分别在两处选取插值中心的差在固定壁上至多 $C/R$，这里可吸收。置
$$
     C(f,w,g)=\langle g,P_S x_3(f,w)\rangle,\qquad
     F(r)=r^6 E[H(f,w)\,\tau^*_{rRn} W_3(t)g],
                \qquad 1\le r\le J=e^{c_1 M}.
$$
$H=X-\sum W_h(t)x_h$，已去掉所有能量至三的部分。以下略去槽值，点表示 $\partial_{\log r}$。有
$$
                         \|F(r)\|\le C r^{-5\delta},
                                                                    \tag{2}
$$
由 $m_{\tau rR}(H)\le C r^{-3-7\delta}$ 和外点的 $C r^{-3+\kappa}$。可先取 $\kappa,\nu\ll\delta$。

## 在每个相对尺度上计算低列配对

对 $h\le3$ 的固定内部不变标签 $z$ 记
$$
             N_h(r;z,g)
                  =r^6 E[W_h(t)z\,\tau^*_{rRn}W_3(t)g].
$$
按 $t_r=t+\log r$ 的自身单位和 (3) 两点公式，
$$
 \begin{aligned}
     \|N_h\|+\|\dot N_h\|
          &\le C a(t)r^{3-h+\varepsilon}
                                    &&(0<h<3),\\
      N_3(r;z,g)&= \langle P_S z,\,
                        r^{-2\beta}g_0(\beta)g\rangle
                                      + O(a(t)r^\varepsilon),\\
      \dot N_3(r;z,g)&= -2\langle P_S z,\,
                        r^{-2\beta}\beta g_0(\beta)g\rangle
                                      + O(a(t)r^\varepsilon).
 \end{aligned}                                                       \tag{3}
$$
这里 $\varepsilon>0$ 可在 $\delta$ 之后先定充分小，之后才取 $\kappa,\nu$ 小。确实对每个固定 $r$ 两处换算矩阵为 $r^{-h}T_h(t,\log r)$ 和 $r^{-3}T_3(t,\log r)$，矩阵范数各至多 $r^\kappa$（未计标量）。要读导数，只在这个固定 $r$ 下将第二位置移动为 $r e^s n$ 后对 $s$ 在零求导，两枚换算不变。由[实际表变化 (6)](identity.md#大图与各片的求和)和有限表读法，
$$
 \begin{aligned}
    \| B_3(t_r)-B_3(t)\|&\le C a(t)(\log r)r^\nu,\\
       T_3(t,\log r)|_S&=r^{-\beta}
                   +O\big(a(t)(1+\log r)^2 r^{2\kappa+\nu}\big).
 \end{aligned}
$$
后一式用 $T'=-B_3 T$ 的常数变易及 $b_3-\beta=O(a)$。各次换算矩阵保持 $S$ 与其正交补，因为与 $\Gamma$ 对易。故在 $N_3$ 的两侧各有同一个 $r^{-\beta}$，给 (3)。基点下标为零的真空项有 $O(e^{-c M})$ 的固定距离上盖，用[实际均值 (5)](insertion.md#体积项)。下文不把它乘增长幂积分。

## 移动外点

对原点附近的 $H$ 和位于 $rn$ 的 $W_3(t)g$ 作一次 $k_n$ 的[全图 Ward 式 (2)](shape.md#固定半径上的-ward-式)。外点处速度为 $r^2 n$，一次部分为 $2r$ 倍单位矩阵。内侧用完整 $\mathcal K_r H$。乘 $r^5$ 后有
$$
       \dot F+2\beta_3 F+
             r^5 E[(\mathcal K_r H)\,\tau^*_{rRn}W_3(t)g]
                                      =O(a(t) r^{-3\delta}).
                                                                    \tag{4}
$$
这里先在 $rR$ 单位操作，令 $H$ 是不变的原始格读数。对当前单位的真实外点，伸缩作用为 $3+B_3(t_r)$，配对后将其换回原来 $g$ 槽的 $3+\beta$ 只付上述换算误差乘高带费用。外点的小壳特殊共形余项和外部体积估计均付 $O(a(t_r))$ 乘 $H$ 的 $m$。外部求和所需最远半径可取 $\exp(c_2M)$ 倍当前半径，$c_1,c_2$ 先固定小使所用所有位置在内段，并使各个指数截断和格点误差在乘回 $r$ 的固定幂后仍可计入 (4)。每个外部环上先在 $\tau rR$ 内壁预测 $H$，再按[内部反号偶预测](../pulse/direction.md#原格的一个偶读数估计)使用整个中心团。因而不把 $H$ 的各个原始项分别估计。配对时可先在最邻近的整格外点读通量，再换回插值的位置导数。所有差分只在外点作用。

为代入[变半径壳 (1)](enlarge.md#固定内团和变半径壳)，注意全格平移不变性给
$$
     r^5 E[(\partial_n H)\,\tau^*_{rRn}W_3g]
            =-r^{-2}(\dot F-6F)+ O(e^{-c M}).
$$
先把格差移到外点，再用外点二阶格差上盖比较插值导数。对 $W_h x_h$ 的对应量也是 $-r^{-2}(\dot N_h-6 N_h)$ 加此误差。由 (3)，凡 $1<h<3$ 的导数项经 $r^{-2}$ 后都是 $O(a(t)r^{1-h+\varepsilon})$。同理 $2<h<3$ 的 $\mathcal P$ 项经 $r^{-1}$ 后是 $O(a(t) r^{2-h+\varepsilon})$，都可用 $C a(t) r^{-2\delta}$。这两个严格不等号由[低层从远处排除](enlarge.md#从远处排除低层)保证。

对 $h=3$ 代入
$$
         N(r)=r^{-2\beta_3} g_0(\beta_3) C,\qquad
                         \dot N=-2\beta_3 N .
$$
$(3)$ 中的 $N_3(r;x_3,g)$ 与 $\dot N_3(r;x_3,g)$ 的两个误差都有额外因子 $r^{-1}$ 或 $r^{-2}$。因此 (4) 变成
$$
 \begin{aligned}
    \dot F+2\beta_3F
       -\frac\alpha{r^2}\big(\dot F-6F+\dot N-6N\big)
       +\frac{\mathcal P}r(F+N)
                         &=O(a(t)r^{-\delta/2}).
 \end{aligned}                                                       \tag{5}
$$
记号仍是 $\alpha=\rho^2/4$，$\mathcal P=\rho(\beta_2-\beta_1)$。整个推导只对真实位置作一次导数，没有把 (2) 的定性小量求导。

## 积到远壁

$L=F+N$ 由 (5) 满足
$$
     (1-\alpha/r^2)\dot L+
        \left(2\beta_3+6\alpha/r^2+\mathcal P/r\right)L
                                 =O(a(t)r^{-\delta/2}).
$$
设
$$
 \Lambda(r)= r^{-2\beta_3}g_0(\beta_3)
            (1-\alpha/r^2)^{-3-\beta_3}
           \left(\frac{1+\rho/(2r)}{1-\rho/(2r)}\right)^{\beta_2-\beta_1}.
$$
三份矩阵在不同槽上可交换，直接对数微分得 $\Lambda$ 满足齐次方程。其逆至多 $C r^{2\kappa}$。在 $J$ 处，(2) 给
$$
      \Lambda(J)^{-1} L(J)= C+O(J^{-4\delta}+J^{-1})=C+O(a(t)),
$$
因 $\nu$ 可在 $c_1,\delta$ 之后充分小。将非齐次式左乘 $\Lambda^{-1}$，对 $d\log r$ 从 $1$ 积到 $J$，右侧总费用 $O(a(t))$。得到
$$
                   F(1)+N(1)=\Lambda(1) C+O(a(t)).
$$
左边正是 $X$ 配在 $n$ 的 $W_3g$，误差 $O(a(t))$，由 (3) 和真空均值尾。用[固定三点几何 (4)](shape.md#三枚三次标量腿)，三边分别为 $\rho,1+\rho/2,1-\rho/2$。后两条边的幂恰为 $\Lambda(1)g_0(\beta_3)^{-1}$，两侧消去即证 (1)。这里无需把无界距离的三点直接用固定几何近似，也没有以固定的大观察半径代替三次对偶行。
