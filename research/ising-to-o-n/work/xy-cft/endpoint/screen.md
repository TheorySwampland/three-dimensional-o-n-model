# 超一次增长失败时未删图上的快速贯穿

**原格推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。沿用[薄层](plate.md)的两窗 $w_\pm$、普通桥的真实时间 $T$ 及 $g,X,a,b,\Gamma,U,V$。按普通桥的自身二点归一，记 $N_{\rm ord}$ 为普通桥的不同访问点数。先取有限自由盒穷竭，再改变半径。下述快速贯穿不需在诱导子图上重算。

## 结论

若不存在 $p>1$ 使 $X_s/X_R\lesssim(s/R)^p$ 对 $1\le s\le R$ 一致成立，则有固定 $\kappa,c>0$ 和二进 $s,R/s\to\infty$，使
$$
 \begin{gathered}
       g_{2R}\ge\kappa a_R,\quad
             V_s\ge c\bar V_R,\quad U_s\ge c\bar U_s,\\
       \boxed{\quad
        \frac{T(S_s)+N_{\rm ord}(S_s)}{\Gamma_s}
                    \longrightarrow0\qquad\text{依概率},
       \quad}\qquad
       S_s=\{y:R/2\le |y|_\infty<R/2+s\}.
 \end{gathered}                                                       \tag{1}
$$
这两枚窗支撑分处层的两侧，每一条实走步列都必须通过。故只需对 (1) 几何中的某个正时间门槛证统一正概率下界，便有超一次增长。这里不要求预先知道普通历史或所有格距的二荷历史。

若 $\bar V_R/V_R$ 无界，用[未删图比较的证明](flat.md#一致下界的充要条件)即可得到 (1)，且有一阶矩收敛到零。具体地，$\bar U_R/U_R$ 无界时直接用[薄层的幂界 (7)](plate.md#无界跌幅时不必删点)。其余情形取 $u$ 使 $V_u/\bar V_u\to0$，$V_s=\bar V_u$，$R\ge u$ 使 $U_R$ 取未来最小值。按[历史比 (6)](plate.md#在整个长区间选取内端)及 $\bar U_R\lesssim U_R\le U_u$，有 $\bar V_R\lesssim\bar V_u$。$s$ 是二荷纪录，故 $U_s\asymp\bar U_s$。

若 $\bar V_R\lesssim V_R$，还能要求区间上 $U_l\asymp U_R,V_l\asymp V_R$ 对 $s\le l\le R$ 成立。此时[未删图一次时间 (2)](flat.md#一致下界的充要条件)恰给 $ET(S_s)\asymp\Gamma_s$。以下证明仍有 (1)，并说明哪一部分付了这份期望。

## 一条普通桥的薄层时间矩

取[长区间的高斯子列](flat.md#只有高斯场的长区间)内部的母半径 $R$，距离两端的指标差趋于无穷。再抽取[普通时钟 (2)](closure.md#结论)的共同极限，$\alpha>0$ 固定，磁二点在该单位下仍满足 $G(x)\asymp |x|^{-2}$。设 $0<\delta\le1/64$ 二进，先固定。置
$$
       S(\delta)=\{x:1/2\le |x|_\infty<1/2+\delta\},
       \qquad L_\delta=\log(1/\delta).
$$
在极限的普通桥上记 $Z_\delta$ 为该层的占据时间，即 $T(S_{\delta R})/\Gamma_R$ 的分布极限。两端按 $w_\pm$ 的连续窗 $f,g$ 归一，紧支大球 $E$ 取到包含两窗和整层。矩及 Laplace 公式可用于这些窗，因为边界零测，且按[真实时间的碰撞控制](truncate.md#时间矩的对角尾)可先以光滑窗作内外逼近。

有常数 $c,C>0$，对每个 $j\ge1$，
$$
         c^j j!\,\delta^j L_\delta^{j-1}
           \le E Z_\delta^j
           \le C^j j!\,\delta^j L_\delta^{j-1}.                     \tag{2}
$$
确实对于所有 $y\in S(\delta)$，
$$
       \int_{S(\delta)} G(x-y)\,dx\asymp\delta L_\delta .            \tag{3}
$$
上界用半径 $\delta$ 小球及外部二进壳，半径 $h\ge\delta$ 的壳内体积至多 $C\delta h^2$。下界选 $y$ 达到最大绝对值的一面，保留该法向的一段长度 $\delta$，另两坐标向内移动 $h$ 至 $3h/2$，取 $2\delta\le h\le1/8$ 的二进数。不同壳给出的区域不交，每档至少贡献 $c\delta$。在 (1) 所引的时间矩中，$Gf,Gg$ 在层上有正上下界。第一枚标记付层体积，其余依次用 (3)，即得 (2)。

## 正时间的概率

给定 $\lambda>0$，写 $W=\mathbf1_{S(\delta)}$ 为乘法算子，
$$
                  u=G_E(I+\lambda W G_E)^{-1}g .
$$
它几乎处处非负，由[真实桥的 Laplace 公式](closure.md#结论)对任意非负首窗取 $w=\lambda W/\alpha$ 即知。等式
$$
                 u+\lambda G_E W u=G_Eg
$$
在 $S(\delta)$ 上积分，用 (3) 得
$\lambda\int_{S(\delta)}u\lesssim L_\delta^{-1}$。再与 $f$ 配对，所以
$$
          E(1-e^{-\lambda Z_\delta/\alpha})\lesssim L_\delta^{-1}.
$$
令 $\lambda\to\infty$，结合 (2) 得
$$
 \boxed{\qquad
       \frac{c}{L_\delta}\le
       \Pr\{Z_\delta>c\delta L_\delta\}\le
       \Pr\{Z_\delta>0\}\le\frac{C}{L_\delta}.
       \qquad}                                                      \tag{4}
$$
下界只需从 $E Z_\delta\gtrsim\delta$ 中扣除 $0<Z_\delta\le c\delta L_\delta$ 的贡献，取 $c$ 充分小，再用二阶矩及 Cauchy。由 (2) 对指数级数求和，还可取
$\Pr\{Z_\delta>t\delta L_\delta\}\lesssim e^{-ct}/L_\delta$ 于 $t\ge1$。

## 回到实走步列

在原列固定 $\delta$，$\Gamma_{\delta R}\asymp\delta\Gamma_R$，常数与 $\delta$ 无关。对 (4) 的首个事件用开集下极限，对任意固定正时间门槛用闭集上极限。于是可在 $\delta\downarrow0$ 时按对角取 $R$，置 $s=\delta R$，使
$$
 \frac{c}{\log(R/s)}\le
  \Pr\{T(S_s)>c\Gamma_s\log(R/s)\}
    \le\Pr\{T(S_s)\ge\epsilon_s\Gamma_s\}
    \le\frac{C}{\log(R/s)},\qquad \epsilon_s\to0 .
$$
例如先指定 $\epsilon_s=\delta$ 再选母半径，热力学穷竭用上、下极限亦可。每次可同时包含有限多个 $\delta$。因此在同一母格距上也可取任意长一段连续二进厚度，并要求全段每个门槛有上述界。

给定步列后，$0\le T(S_s)\le N_{\rm ord}(S_s)$，且条件均值至少为 $c N_{\rm ord}(S_s)$，由[单点的实际时间密度](../kelvin/jump.md#只运行反距离量级以上的时间)逐点成立。因此条件于步列有固定正概率达到 $c N_{\rm ord}(S_s)/2$，这也给出不同点数的概率上界。得 (1)。特别，长区间高斯备选中不能由未删图上的一阶时间下界推断有统一正概率的正常贯穿。尚需利用格点几何或余图响应来排除这一情形。
