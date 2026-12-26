# 局部总荷读数的精确真空代价

**研究定理，推导待复核。** 在[任意实质量单侧真空](fullmass.md#结论)上，用 $j^0$ 表实际单位磁通流的法向分量，$c_e=e/(2\pi)$，$w=\rho(\{0\})$ 为[动能单位的 Maxwell 留数](../gauge/spectrum.md#两个随质量单调的量)。本文允许时间窗随观测改变，并且在类空补中**只调同一法向分量**。这样可从[多尺度判据](sumcharge.md)去掉低频速率条件。关键步骤是把质量谱投影用于一枚法向流的真空向量，而不要求它作用于局部代数。

## 结论

在实时间 $(s,x)\in\mathbb R\times\mathbb R^2$ 中，令 $D_R=\{|s|+|x|<R\}$，开类空补 $D_R'=\{|x|>R+|s|\}$。固定 $1<\beta<2$。取所有时空光滑紧支实测试 $A$，时间为 Gevrey 阶 $\beta$，满足
$$
     A(s,x)=g(s)\quad (|x|\le R+|s|),\qquad \int g(s)\,ds=1.
                                                                    \tag{1}
$$
既可以限定 $g$ 非负、偶，也可以不加这两个限制。则
$$
  \boxed{\qquad
     \inf_{A\ \mathrm{如}\ (1)}
               \|j^0(A)\Omega\|^2=2 c_e^2 w R .\qquad}              \tag{2}
$$
即使要求 $A$ 为一份满足 (1) 的张量窗加一份支撑紧含于 $D_R'$ 的实窗，答案仍相同。允许类空补窗有符号，不给其大小或最远支撑的一致上界。

特别地，$w=0$ 当且仅当对逐渐增大的双锥有这样的局部荷测试，真空二阶矩趋于零。此时可令 $R_n\to\infty$，取 $Q_n=\overline{j^0(A_n)}$，使
$$
      e^{iuQ_n}\to e^{iu\boldsymbol Q}\ \text{强，局部一致于 }u,
            \qquad Q_n\to\boldsymbol Q\ \text{按强预解意义}.       \tag{3}
$$
这里 $\boldsymbol Q$ 是全部点词的整数荷直和标号。对给定的 $R$，(2) 是单个真实连续律上的下确界，无须更换质量。此处不从 $w>0$ 推断单极长程序，亦不从二阶矩下界排除不带矩控制的其它逼近。

## 标量谱和单楔的实向量

写 $E=E_M(k)=\sqrt{M^2+|k|^2}$，在
$$
   \mathcal L=L^2\!\left(d\rho(M)\frac{d^2 k}{(2\pi)^2\,2 E}\right),
       \qquad
   \Phi a(M,k)=\int e^{iEs-ik\cdot x}a(s,x)\,ds\,d^2x
$$
中工作。$M=0$ 时 $1/|k|$ 在二维局部可积。测度缓增，$\|\rho\|\le1$。这里 $\Phi$ 仅是标量 Fourier 限制。实际法向流的[一枚真空向量](../mass/flux.md#两种单场的能量界)按极化等距读成
$$
                   j^0(a)\Omega\ \longmapsto\
                           c_e |k|\,\Phi a .                       \tag{4}
$$
没有把其它磁通分量当作标量场。

对任意楔 $W$，在 $\mathcal L$ 中记
$$
         K(W)=\overline{\{\Phi a:a\in C_c^\infty(W;\mathbb R)\}} .
$$
这是实闭子空间，且对每个有界实 Borel 乘子 $b(M)$，
$$
                         b(M)K(W)\subset K(W).                     \tag{5}
$$
列出一枚标量向量的证明，以免从整个楔代数上的谱作用推出未证的单流结论。

取 $W=\{x_1>|s|\}$，$\Lambda_u$ 是把 $s+x_1$ 乘 $e^u$ 的 Lorentz 推进。质量层上的测度不变，$V(u)\psi(p)=\psi(\Lambda_{-u}p)$ 是强连续酉群，$p=(E,k)$，令 $V(u)=e^{iuK}$。令
$\Theta\psi(M,k_1,k_2)=\overline{\psi(M,k_1,-k_2)}$。
对上述实 $a$，
$$
              e^{-\pi K}\Phi a=\Theta\Phi a .
$$
确实 $V(u)\Phi a$ 以被积相位 $i p\cdot\Lambda_u(s,x)$ 延拓，点积取 Minkowski 号。若 $u=v+i\theta$、$0\le\theta\le\pi$，相位实部非正，由 $\Lambda_v$ 保持右楔且 $E\ge |k_1|$ 即得。对紧的实快度段积分分部，$\Lambda_{-u}p$ 至少一个分量的模不小于 $c|p|$，所以在整个闭条带内有任意阶动量快降。在 $i\pi$ 恰为所述反酉作用。先截 $K$ 的有界谱带再送截断，得上式。

$\Phi C_c^\infty(W;\mathbb C)$ 在 $\mathcal L$ 稠密。对其正交补向量与支在楔内的一份复测试配对，作小实平移，配对仍零。先按正能延拓时间平移，再在正虚时间内按谱锥延拓空间平移，故对任意实平移均为零。分割任意时空测试即得正交于全部 Fourier 限制，按缓增测度的 Fourier 唯一性只剩零。这个稠密包在实推进下不变，故为 $e^{-\pi K}$ 的图核心。事实上先作实推进的窄高斯卷积，它把 Hilbert 空间连续送入图域，在图域上强逼近恒等。输入端用稠密包逼近，输出端用 Riemann 和即得。

因此 $K(W)=\operatorname{Fix}(\Theta e^{-\pi K})$。反向包含只须在图核心上逼近固定向量，再对每个逼近项取其与 $\Theta e^{-\pi K}$ 像的平均，正好是相应测试的实部。每个 $b(M)$ 同时与 $\Theta$ 和推进群对易，得到 (5)。平移及空间旋转不动 $M$，所以 (5) 对所需任意平移、空间转动后的楔成立。

## 类空补内的法向读数

在 $\mathcal L$ 忘掉复数乘法，记 $K_R$ 为 $|k|\Phi a$ 的实闭线性包，$a$ 取支撑紧含于 $D_R'$ 的实光滑紧支测试，时间 Gevrey 阶 $\beta$。则
$$
       b(M)K_R\subset K_R,\qquad
       P_R=\operatorname{proj}_{K_R^\perp}
                       \ \text{与每个实 }b(M)\text{ 交换}.          \tag{6}
$$
这里正交投影按实内积取。第二式由第一式及实乘子的自伴性。

证明首式时，先将 $a$ 分成有限份，每份支在一只楔
$$
                 W=\{x\cdot n>|s|+R+\delta\},\qquad \delta>0 .
$$
这样的楔覆盖开类空补。分割可只用通常光滑函数。由 (5)，$b(M)\Phi a$ 可在 $\mathcal L$ 中用实 $a_j\in C_c^\infty(W)$ 的 $\Phi a_j$ 逼近。要恢复式 (4) 的 $|k|$ 因子，取足够窄的实 Gevrey 时空近似单位 $\chi_\epsilon$，则
$$
        |k|\Phi(a_j*\chi_\epsilon)
              \longrightarrow b(M)|k|\Phi(a*\chi_\epsilon)
                              \quad(j\to\infty).
$$
因为 $|k|\Phi\chi_\epsilon$ 对固定 $\epsilon$ 有界。所有卷积窗都严格支于 $D_R'$，余量与 $j$ 无关。再送 $\epsilon\downarrow0$，用 $|k|\Phi a\in\mathcal L$ 得 (6)。

## 在外部优化后只剩零质量

固定一份实偶非负 $g$，时间紧支 Gevrey，积分一。对 $u\in\mathbb R$ 写
$$
        g_u(s)=\tfrac12(g(s-u)+g(s+u)),\qquad
        v(u)=P_R |k|\Phi (g_u\otimes h).
$$
这里 $h$ 只须实光滑紧支，在 $|x|\le R+\max_{\operatorname{supp}g}|s|+|u|+\delta$ 上为一，$\delta>0$ 任意。改变 $h$ 只差一份外部窗，故 $v(u)$ 唯一。在任意 $u$ 紧段，可取同一只足够大的 $h$，于是 $v$ 强光滑。

由 $E^2=M^2+|k|^2$ 有
$$
                  v''(u)=-M^2v(u),\qquad v'(0)=0 .                 \tag{7}
$$
确实 $M^2$ 与 $P_R$ 交换可先按 (6) 截谱。余下的 $-|k|^2$ 作用把 $h$ 改成 $\Delta h$，其支撑已经在 $D_R'$ 内，故投影后消失。在 $M$ 的每个有界谱片上解 (7)，撤截断得 $v(u)=\cos(uM)v(0)$。

现在把 $g_u$ 在 $0\le u\le T$ 上均匀平均成 $g^{[T]}$。它仍为非负实偶 Gevrey 紧支窗，积分一。选一份覆盖全部这些时间的 $h_T$，则
$$
   P_R |k|\Phi(g^{[T]}\otimes h_T)
        =\frac{\sin(TM)}{TM}v(0)\ \longrightarrow\
              \mathbf1_{\{0\}}(M)v(0) \quad\text{强}.              \tag{8}
$$
左边的范数对每个固定 $T$ 就是允许加上任意外部窗后范数的下确界，由 $K_R$ 的定义。选择一枚有限精度的逼近时只需要一个真实紧支测试。由 (6)，右端是对 $\mathbf1_{\{0\}}(M)|k|\Phi(g\otimes h)$ 的同一正交投影。因此 (2) 的左端至多
$$
                  c_e^2\|\mathbf1_{\{0\}}(M)v(0)\|^2.               \tag{9}
$$

## 零质量的圆盘容量

令
$$
      \mathcal D(u)=\int_{\mathbb R^2}
                    |k|\,|\widehat u(k)|^2\frac{d^2 k}{(2\pi)^2}.
$$
对任意满足 (1) 的实 $A$，置
$$
       u_A=\int \cos(s\sqrt{-\Delta}) A(s,\cdot)\,ds .
$$
它光滑紧支，且在 $|x|<R$ 为一。事实上以每个 $s$ 的空间形状作波动方程的初始位移，其时间 $s$ 的值在此圆盘只读取 $|x|<R+|s|$ 中的常量 $g(s)$。有限传播的能量论证见[固定窗必要性](sumcharge.md#固定时间窗的必要性)。

零质量处 $\Phi A$ 等于 $\widehat u_A$ 加 $i$ 乘另一实空间函数的 Fourier 变换。权 $|k|$ 下的实交叉项为零。故按 (4)
$$
       \|j^0(A)\Omega\|^2
             \ge \tfrac12 c_e^2 w\,\mathcal D(u_A).
                                                                    \tag{10}
$$

实光滑紧支函数在半径 $R$ 圆盘上为一时，$\mathcal D$ 的下确界恰为 $4R$。要求在圆盘的一份开邻域上为一时也相同。这里给出常数。以
$$
   \sigma_R(x)=\frac2\pi
            \frac{\mathbf1_{|x|<R}}{\sqrt{R^2-|x|^2}},\qquad
   U_R(x)=\int\frac{\sigma_R(y)}{2\pi|x-y|}\,d^2 y
$$
为面密度和势。$\int\sigma_R=4R$。当 $|x|<R$ 时，以 $x$ 为中心取极坐标，把相反方向合为一条弦。弦上的积分恰为
$\int_{-a}^a (a^2-v^2)^{-1/2}dv=\pi$，$a$ 是弦半长，故 $U_R=1$。由于 $1/(2\pi|x|)$ 的 Fourier 变换为 $1/|k|$，
$$
       \int\frac{|\widehat\sigma_R(k)|^2}{|k|}
                            \frac{d^2 k}{(2\pi)^2}
            =\int \sigma_R U_R=4R .
$$
核及能量等式都可将 $1/|k|$ 写成 $\pi^{-1/2}\int_0^\infty t^{-1/2} e^{-t|k|^2}\,dt$ 先作高斯积分，由非负性相加。对任意所述 $u$，$\int u\sigma_R=4R$，故 Cauchy–Schwarz 得 $\mathcal D(u)\ge4R$。

反向取 $R'>R$，对 $U_{R'}$ 作足够窄的非负光滑卷积，保留在稍大圆盘内为一，$\mathcal D$ 至多 $4R'$。再以半径 $L$ 光滑截断。截下的尾在二倍壳 $r\asymp 2^nL$ 上分片，因势和梯度分别为 $O(r^{-1}),O(r^{-2})$，每片的 $L^2$ 范数为 $O(1)$，梯度二范数为 $O(r^{-1})$。由 Fourier 插值每片的 $\mathcal D^{1/2}$ 为 $O(r^{-1/2})$，故整个尾趋零。最后 $R'\downarrow R$，得到容量结论。

结合 (10) 已得 (2) 下界。为取上界，选 $h$ 为上述在稍大圆盘上恒一的逼近，令 $g$ 支撑足够小。按 (9) 及 $\|\widehat g\|_\infty\le1$，
$$
     c_e^2\|\mathbf1_{\{0\}}(M)v(0)\|^2
        \le c_e^2\|\mathbf1_{\{0\}}(M)|k|\Phi(g\otimes h)\|^2
        \le \tfrac12 c_e^2 w\,\mathcal D(h).
$$
这里第一步用 (6) 及内区留有任意正余量即可。送 $\mathcal D(h)\downarrow 4R$ 完成 (2)。

## 以同一批窗读取各个扇区

每个满足 (1) 的 $A$ 在紧含于 $D_R$ 的局部场上都实现精确荷旋转。先用同一时间窗取空间截断充分大的张量测试，按[覆盖荷的局部作用](shifter.md#覆盖荷的局部作用)有指定的交换子。差窗支在 $|x|\ge R+|s|$，对严格内置的盒子仍有类空余量，故交换子为零。整级数给酉群关系。

若 $w=0$，对任意 $R_n\uparrow\infty$ 和任意 $\epsilon_n\downarrow0$，按 (8) 后的外部逼近取 $\|Q_n\Omega\|\le\epsilon_n$。由[有界变换作用真空的稠密性](sumcharge.md#到全部扇区)得到 (3)。这里仅使用真空噪声和局部相位关系，无需单极间的强交换。若 $w>0$，(2) 给每个这样的测试至少 $2 c_e^2 w R$ 的二阶矩，阻止同样的真空范数逼近。这个区别直接来自法向流的正谱。
