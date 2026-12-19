# 时间键的高斯表示和单侧低能投影

取三维最近邻 XY，时间步为一层，时间边强度为固定 $\beta>0$，横截面为自由 $B_R$。写
$$
 P=K_R/\lambda_0,\qquad H=-\log P,\qquad
 \Pi_E=\mathbf1_{[0,E]}(H),\qquad
 A_f=\sum_{x\in B_R} f_x e^{\mathrm i\omega_x}
$$
为层空间上的算子，$f$ 可取复权。全格齐次正场 $h$ 相对于零场的单位体积增压记为 $p(h)$。下文估计 $\|A_f\Pi_E\|$，即输入可为整个低能带中的任意单位向量，输出包含任意高的激发。等价地，这是一层内磁化二阶矩的带上一致上界。

## 结论

对 $0\le E\le1$、$0<\delta\le1$、$s>0$，
$$
 \boxed{\quad
 \|A_f\Pi_E\|^2
 \le C_\beta\left[
     \frac{\|f\|_2^2}{\delta}
    +\frac{\big(E+\delta+\sum_x p(s|f_x|)\big)^2}{s^2}\right].\quad}        \tag{1}
$$
所有 $\ell^p$ 范数使用计数测度。若有常数 $C_0$、$1<\sigma\le2$ 使 $p(h)\le C_0 h^\sigma$，令 $a=2-2/\sigma$，则
$$
 \boxed{\quad
 \|A_f\Pi_E\|^2
 \le C\left[
 \|f\|_2^{2a/(1+a)}\|f\|_\sigma^{2/(1+a)}
       + E^a\|f\|_\sigma^2\right].\quad}                                 \tag{2}
$$
只需对充分小的正场假设此式，因 $p(h)\le h$。

在 $\beta_\chi$，若另有[二阶矩体积](../lee/volume.md) $Q(h)=hM(h)\xi(h)^3$ 在零附近有界，$\xi$ 取横向二阶矩长度，则可取 $\sigma=6/5$。此时
$$
 \|A_f\Pi_E\|^2\le
 C\left[\|f\|_2^{1/2}\|f\|_{6/5}^{3/2}
                   + E^{1/3}\|f\|_{6/5}^2\right].
$$
特别地，只要 $f$ 的支撑点数至多 $d^2$，就有
$$
 \boxed{\quad \|A_f\Pi_E\|^2\le C d(1+E d)^{1/3}\|f\|_2^2.\quad}          \tag{3}
$$
若 $T=\mathcal T_R$ 为历史纪录，在 $1\le j\le T$、$d\le C_1 R$ 时可取 $E=E_j(R)\le C j/R$，得到 $C d(1+j d/R)^{1/3}$ 倍的平方范数。对方片上的单个首态，有条件地改进了[局域磁化矩](moment.md)的 $Cj d$。式 (1) 的一般形式不假设临界指数，也不要求 $Q$ 有界。

## 高斯平移

令 $F=\operatorname{Re}A_f$，将一层角变量嵌入 $\mathbb R^{2|B_R|}$ 为
$X(\omega)=(\cos\omega_x,\sin\omega_x)_{x\in B_R}$。则
$F(\omega)=b\cdot X(\omega)$，其中 $b=(\operatorname{Re}f_x,-\operatorname{Im}f_x)_x$，$|b|=\|f\|_2$。对实 $t$ 有
$$
 \|e^{tF}P e^{-tF}\|\le \exp(t^2\|f\|_2^2/(2\beta)).                  \tag{4}
$$
实际上，除去两侧的同一乘因子和整体正常数，原核为
$\exp(-\beta|X(\omega)-X(\omega')|^2/2)$。对差 $D=X(\omega)-X(\omega')$ 完成平方，
$$
 e^{-\beta|D|^2/2+t b\cdot D}
   = e^{t^2|b|^2/(2\beta)}e^{-\beta|D-t b/\beta|^2/2}.
$$
将末项写成协方差 $\beta I$ 的中心高斯向量 $k$ 的特征函数。原核由此分解为 $P=C^*C$，其中 $C$ 把层函数乘以 $\lambda_0^{-1/2}\exp[(U(\omega)+\beta|B_R|)/2]$，再以 $e^{-\mathrm i k\cdot X(\omega)}$ 对层 Haar 测度积分，输出在高斯 $L^2$ 中。平移对应于 $C^*$ 与 $C$ 间插入模一乘因子 $e^{-\mathrm i t k\cdot b/\beta}$，$\|C\|^2=1$ 给出 (4)。层内势 $U$ 及自由侧壁均完全保留。

对复 $t$，虚部只在外侧增加酉共轭，故同样上界可用 $|t|$。在 $f\ne0$ 时对整函数 $t\mapsto e^{tF}P e^{-tF}$ 用半径 $\sqrt{2\beta}/\|f\|_2$ 的 Cauchy 估计，得到
$$
 \boxed{\quad
 \|[F,[F,P]]\|=\|F^2P+PF^2-2FPF\|
               \le e\|f\|_2^2/\beta.\quad}                             \tag{5}
$$
$f=0$ 时显然成立。

## 选择极大向量再读高能尾

取 $V=\|F\Pi_E\|$。因 $P$ 紧，$\Pi_E$ 有限秩，故有单位 $v\in\operatorname{Ran}\Pi_E$ 满足
$$
 \Pi_E F^2 v=V^2 v.
$$
此处特意在整个谱带中选极大向量，因为一般输入时 $F^2$ 与 $P$ 不对易。由 $P v\in\operatorname{Ran}\Pi_E$ 得
$$
 \langle Fv,P Fv\rangle
 \ge V^2\langle v,Pv\rangle-\frac{e}{2\beta}\|f\|_2^2
 \ge e^{-E}V^2-\frac{e}{2\beta}\|f\|_2^2.
$$
另一方面令 $L=E+\delta$，由谱分解，
$$
 \langle Fv,P Fv\rangle
 \le e^{-L} V^2+(1-e^{-L})\|\Pi_L F v\|^2 .
$$
所以
$$
 V^2\le
 \frac{e\|f\|_2^2}{2\beta(e^{-E}-e^{-L})}
 +\frac{1-e^{-L}}{e^{-E}-e^{-L}}\|\Pi_L F\Pi_E\|^2.                     \tag{6}
$$
第二个系数在 $\delta\ll E$ 时可能很大。要证 (1)，改用 $L=2E+\delta$，此时该系数在 $0\le E\le1$、$0<\delta\le1$ 内一致有界，第一项至多为 $C_\beta\|f\|_2^2/\delta$。对 $\operatorname{Im} A_f$ 同理。两实部范数平方相加控制 $\|A_f\Pi_E\|^2$，因为它们都是实值乘算子。这也给出可配合任意带间估计的版本
$$
 \|A_f\Pi_E\|^2\le
 C_\beta\left[\|f\|_2^2/\delta+\|\Pi_{2E+\delta} A_f\Pi_{2E+\delta}\|^2\right].
                                                                            \tag{7}
$$
最后一步用压缩后的实部、虚部范数均不超过原压缩算子的范数。

由[实场变分式 (4)](band.md)对 $\operatorname{Ran}\Pi_L$ 中任意单位向量 $u$ 及任意 $s>0$ 有
$$
 s\,|\langle u,A_f u\rangle|\le L+\sum_x p(s|f_x|).
$$
这使用真实的传递范数和全格正场压强的棋盘比较。于是压缩后的 $F$ 及 $\operatorname{Im}A_f$ 范数均由右边除以 $s$ 控制，代入 (6) 即得 (1)。

## 优化

若 $p(h)\le C_0 h^\sigma$，取 $s=(E+\delta)^{1/\sigma}/\|f\|_\sigma$，(1) 右侧至多为常数倍的
$$
 \delta^{-1}\|f\|_2^2+ (E+\delta)^a\|f\|_\sigma^2.
$$
选择 $\delta=(\|f\|_2/\|f\|_\sigma)^{2/(1+a)}\le1$ 即得 (2)。

在上述 $Q$ 有界的假设下，取 $r=\lceil C (hM(h))^{-1/3}\rceil$。$C$ 充分大时横向行和至少一半在半径 $r$ 内，由 $K_h\le G/2$、Ward 等式和[临界滑动红外界](../infrared/scale.md)，有
$$
 M(h)/h\le X_r\le C r^2.
$$
故 $M(h)\le C h^{1/5}$，$p(h)\le hM(h)\le C h^{6/5}$。代入 (2) 并用 $\|f\|_{6/5}\le d^{2/3}\|f\|_2$ 即得 (3)。在纪录窗口，[主文的边际能量估计](proof.md)及[整数倍平方界](mass.md)给 $E_j\le C j/R$。由临界 $T=o(R)$ 该能量在大半径至多一，小半径直接用 $\|A_f\|\le d\|f\|_2$ 调整常数即可。

式 (5)–(7) 没有利用临界性，因而在一般有序相也成立。临界输入在从正场体积假设推到 (3) 及在纪录窗口应用时。该估计控制了全部输出通道的和，仍未给出足以约束纪录荷数的下界。
