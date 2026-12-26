# 用真实法向磁通测总荷的无隙判据

**研究定理，推导待复核。** 在[全质量的实时间点词直和](fullmass.md#结论)上用[局部磁荷公式](shifter.md#覆盖荷的局部作用)。不要求 $\mathcal H_0=\mathcal V$。能量及测试均取实际连续理论的物理单位。记 $\boldsymbol Q$ 为整数总荷，$\rho$ 为[磁通谱测度](../gauge/spectrum.md#从法向读数取零横动量)，$0<\|\rho\|\le1$。对 $r>0$ 定义
$$
    D(r)=\int\frac{d\rho(M)}{\sqrt{M^2+r^2}},\qquad
    F(r)=\int\frac{r\,d\rho(M)}{M^2+r^2}
        =\frac{f(r^2)}{r}\le D(r).
$$
$f$ 是 $J/c_e$ 的横向协方差乘子，$c_e=e/(2\pi)$。令 $r_j=2^{-j}$。$g$ 是任意固定实时间紧支 Gevrey 窗，阶数 $1<\beta<2$，积分一。$Q(g,h)$ 表法向流 $j^0(g\otimes h)$ 的自伴闭包。

## 结论

1. 固定时间窗 $g$。存在实 $h_n\in C_c^\infty(\mathbb R^2)$ 在每个紧集上最终恒为一，且 $\|Q(g,h_n)\Omega\|\to0$，当且仅当
   $$
     \boxed{\quad \int_0^1\frac{dr}{rD(r)}=\infty .\quad}           \tag{1}
   $$
此时可取 $0\le h_n\le1$。

2. 允许时间窗与空间窗一起放大并作有限凸组合。条件
   $$
      \boxed{\quad
        \int_0^1\frac{dr}{f(r^2)}
              =\int_0^1\frac{dr}{rF(r)}=\infty
             \quad}                                                \tag{2}
   $$
足以得到一列法向流测试 $Q_n$，最终覆盖每个固定有界区，且 $\|Q_n\Omega\|\to0$。例如只须 $\liminf_{r\downarrow0} f(r^2)/r<\infty$，或 $f(r^2)=O(r\log(2/r))$。对一般时空窗的精确判据另见下文。
3. 两种构造都有
   $$
       e^{iu Q_n}\ \longrightarrow\ e^{iu\boldsymbol Q}
                    \quad\text{强且在 }u\text{ 紧段一致},\qquad
       Q_n\ \longrightarrow\ \boldsymbol Q
                    \quad\text{按强预解意义}.                      \tag{3}
   $$
若 $f(r^2)\le C r$，已经有 (1)，因而使用一份固定时间窗即可。这一假设包括与有限临界流系数相匹配的低频上界。若只知 Maxwell 零质量原子消失，可用[类空补中优化的法向测试](causalcharge.md#结论)得到 (3)，允许更一般的测试。

## 固定时间窗的必要性

写 $E_M(k)=\sqrt{M^2+|k|^2}$。由[真实法向流的正谱 (4)](../mass/flux.md#两种单场的能量界)，有
$$
 \|Q(g,h)\Omega\|^2
   =\frac{c_e^2}2\int |k|^2 |\widehat h(k)|^2 K_g(k)
                      \frac{d^2 k}{(2\pi)^2},\qquad
 K_g(k)=\int\frac{|\widehat g(E_M(k))|^2}{E_M(k)}\,d\rho(M).
                                                                    \tag{4}
$$
若 (1) 的积分有限，则 $D(r)\to\infty$，故每个 $m>0$ 下 $\rho([0,m])>0$。固定 $m$ 充分小，使 $\widehat g$ 在 $[-2m,2m]$ 的模至少为 $1/2$。因 $M>m$ 的部分对 $D$ 贡献有界，故 $K_g(k)\ge c D(|k|)$ 于充分小的 $|k|$。

不能直接在全部频率以下界代替 $K_g$，时间窗可能有零点。取 $\psi$ 为积分一的空间实光滑紧支函数，用
$$
        \widehat\varphi(k)
           =\widehat\psi(k)\int_{[0,m]}
                    |\widehat g(E_M(k))|^2\,d\rho(M).
$$
则 $\varphi$ 实光滑紧支且 $\int\varphi>0$。确实将乘子写成
$$
       \int g(s)g(u)
                \cos((s-u)\sqrt{M^2-\Delta})\,ds\,du .
$$
齐次 Klein–Gordon 方程的该余弦传播在时间 $v$ 仅扩大支撑 $|v|$。将 $|\partial_t u|^2+|\nabla u|^2+M^2|u|^2$ 在向未来缩小的圆盘积分，边界通量由前两项之和控制，故零初值区域内的依赖锥中能量恒零。解的初值固定为 $\psi$、初速度零，在有界质量段上一切固定阶导数由 Fourier 快降控制，给出所称性质。

在远离零的区域，按 $M$ 作 Cauchy–Schwarz 有
$$
    |\widehat\varphi(k)|^2\le
                  C(1+|k|)|\widehat\psi(k)|^2 K_g(k).
$$
结合低频下界和积分假设，得到
$$
          \int \frac{|\widehat\varphi(k)|^2}{|k|^2 K_g(k)}\,d^2 k<\infty
$$
（同零处取零）。再由 (4)，$|\int \varphi h|\le C\|Q(g,h)\Omega\|$。若 $h$ 在 $\varphi$ 支撑上一致为一，左端有固定正值，必要性成立。

## 两种构造共用的几何级数

令 $G=D$ 或 $F$。$s/r\in[1/2,2]$ 时 $G(s)/G(r)\in[1/2,2]$，故相应积分发散等价于
$$
                    \sum_{j=1}^\infty G(r_j)^{-1}=\infty .
$$
取 $0\le h\le1$ 实光滑紧支，在半径 $2+\max_{\operatorname{supp}g}|s|$ 内等于一。写
$$
   h_j(x)=h(r_jx),\qquad
   g_j(s)=
   \begin{cases}
        g(s) & G=D,\\
        r_j g(r_js)& G=F ,
   \end{cases}
              \qquad X_j=Q(g_j,h_j)\Omega .
$$
两个 $G$ 偶然相等时，按所选的构造分别读取。对 $i\le j$ 有
$$
     |(X_i,X_j)|
          \le C (r_j/r_i)^2 G(r_j).                                \tag{5}
$$
确实在极化 (4) 的质量积分中，$\widehat g_i$ 一致有界。若时间固定，余下项至多
$$
        C D(|k|)\le C(1+r_j/|k|)D(r_j).
$$
若时间一起放大，$|\widehat g_j(E)|\le C r_j/\sqrt{r_j^2+E^2}$，且
$$
  E_M(k)^{-1}\le
      (1+r_j/|k|)(r_j^2+M^2)^{-1/2}.
$$
余下质量积分至多 $C(1+r_j/|k|)F(r_j)$。再用 $|\widehat h_i(k)|\le C r_i^{-2}$ 和 $\widehat h_j(k)=r_j^{-2}\widehat h(k/r_j)$，把 $k$ 改为 $r_j p$。余下积分只须估计 $\int (|p|^2+|p|)|\widehat h(p)|\,d^2p$，得 (5)。

在任意有限段 $a\le j\le b$ 记
$$
     W_{a,b}=\sum_{j=a}^b G(r_j)^{-1},\qquad
     Q_{a,b}=\frac1{W_{a,b}}\sum_{j=a}^b
                            \frac{Q(g_j,h_j)}{G(r_j)}.
$$
后者先在 $\mathcal E$ 求和再取自伴闭包。直接用 (5) 得
$$
   \|Q_{a,b}\Omega\|^2
     \le \frac C{W_{a,b}^2}\sum_{i=a}^b
                      G(r_i)^{-1}\sum_{j=i}^b4^{i-j}
     \le \frac{C'}{W_{a,b}} .                                      \tag{6}
$$
取 $a\to\infty$，选 $b=b(a)$ 使 $W_{a,b}\to\infty$，即得所称测试 $Q_n$。空间窗在固定时间的情形可直接取凸组合，第二种则分别组合时空窗。覆盖每个固定有界区是逐项成立的。

若 $f(r^2)\le Cr$，由 $\rho([0,r])\le2 f(r^2)$，分割 $[r,1]$ 得 $D(r)\le C'(1+\log(1/r))$，故 (1) 成立。此时固定时间版的方差上界为 $C/\log((b+2)/(a+1))$，同步时间版为 $C/(1+b-a)$。仅假设 $\liminf_{r\downarrow0}F(r)<\infty$ 时，二倍档中无限多项 $F(r_j)$ 有界，已足以使用第二种构造。

## 到全部扇区

取任意齐荷局部场多项式 $B$，荷为 $d$。对每个充分大的 $n$，由逐项[覆盖荷的局部作用](shifter.md#覆盖荷的局部作用)及系数和为一，
$$
                   [Q_n,B]=dB\quad\text{于 }\mathcal E .
$$
$Q_n$ 自身是一个线性场测试，指数化和取闭包后，$\bar B$ 的有界变换
$$
             Y_\epsilon=\bar B(1+\epsilon\bar B^*\bar B)^{-1/2}
$$
满足 $e^{iuQ_n}Y_\epsilon e^{-iuQ_n}=e^{iud}Y_\epsilon$。因而对固定 $\epsilon>0$，
$$
   \|(e^{iuQ_n}-e^{iu\boldsymbol Q})Y_\epsilon\Omega\|
               \le |u|\,\|Y_\epsilon\|\,\|Q_n\Omega\| .
$$
由 $Y_\epsilon\Omega\to B\Omega$ 及[开集循环性](wedgeall.md#分时稠密性与公共核心)，这些有界元作用真空后的线性包稠密。故有 (3) 首项，乘以衰减指数积分即得预解收敛。该论证未要求不同尺度的实时间测试彼此交换。
