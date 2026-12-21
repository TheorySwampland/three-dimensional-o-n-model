# 正荷扇区中降荷旋转的长波谱

三维最近邻单位球面铁磁，零场，任意整数 $N\ge3$，$0<\beta<\infty$。取边长 $L\ge4$ 的周期正方形截面 $B$，面积 $A=L^2$，第一个内部平面用 $z=X+\mathrm iY$，$U$ 是任一实单位余轴。沿用[固定荷的首值](charge-face.md)，$\lambda_q$ 为第 $q$ 荷首值，$E_q=\log(\lambda_0/\lambda_q)$，$d_q=E_q-E_{q-1}$。以下为研究证明，待复核。

## 结论

固定整数 $q\ge1$，写 $x=q/A$。在第 $q-1$ 荷且关于 $U$ 为奇的扇区，首值恰为 $\lambda_q$，在横动量零处单重。令 $\delta_q(p)$ 为此扇区再指定横动量 $p\in(2\pi/L)\mathbb Z^2\bmod 2\pi$ 后的首能量减 $E_q$。写 $\omega(p)=4\sum_{a=1}^2\sin^2(p_a/2)$。则
$$
 \boxed{\quad
      0\le 1-e^{-\delta_q(p)}\le \beta\,\omega(p)/x .
 \quad}                                                              \tag{1}
$$
非零 $p$ 时左边严格为正。若 $\beta\omega(p)\le x/2$，则 $\delta_q(p)\le 2\beta\omega(p)/x$。同一动量下不同坐标余轴给出至少 $N-2$ 个互相正交的态。特别，在任意 $q\to\infty$ 的列上，第一非零横动量的这一能量差在 $q\ge8\pi^2\beta$ 时至多为 $8\pi^2\beta/q$，无需预先给定 $q$ 与 $L$ 的倍率。

对 $N\ge4$ 可保留**同一总荷**。指定两个正交平面，取第一平面荷 $q-1$、第二平面荷 $1$，则 (1) 也成立，其能量零点仍为 $E_q$。两个化学势都取 $\mu\in[d_q,d_{q+1}]$ 时，按[多平面合并](charge-sum.md)这是相对整体首态的谱差。仅第一平面加 $\mu$ 时，这支激发相对整体首态的能量是 $\mu+\delta_q(p)$。下文也给出确定的局部生成元所见的谱权。这些是正荷背景中的变分**上界**，没有推出匹配的二次下界，也未假设零场模型在有序区。

## 一　在纵边中间作用

令 $C$ 为无横边的时间卷积算子，$W=\sum_{\{i,j\}\subset B,\ i\sim j}\beta s_i\cdot s_j$。采用转移
$$
                   K=C^{1/2}e^W C^{1/2}.
$$
它与 $e^{W/2}Ce^{W/2}$ 的正谱包括重数相同，且由 $C^{1/2}e^{W/2}$ 逐个本征空间给出同构，保持整体正交作用和横向平移。取此处 $K$ 的第 $q$ 荷单位首向量 $\psi$。它在横向平移下不变，在全体余轴的正交群下也不变。事实上在角 Fourier 及未用坐标的表示中，原转移的首向量各系数几乎处处严格正，两种作用都保持此正锥。用[余轴奇扇区的定理](charge-face.md#奇扇区的首值)，第 $q-1$ 荷的 $U$ 奇子空间上 $K\le\lambda_q I$，第 $q+1$ 荷相应空间上 $K\le\lambda_{q+2} I$。

写
$$
 \begin{aligned}
   D_i&=z_i\partial_{U_i}-2U_i\partial_{\bar z_i}=R_i+\mathrm i S_i,\\
   R_i&=X_i\partial_{U_i}-U_i\partial_{X_i},\qquad
   S_i=Y_i\partial_{U_i}-U_i\partial_{Y_i},\\
   D(f)&=\sum_i f_iD_i,\qquad v_+(f)=D(f)\psi,\qquad
                                     v_-(f)=D(f)^*\psi .
 \end{aligned}
$$
先取实 $f$。$R_i,S_i$ 是反自伴旋转微分，$D_i$ 升一荷，$D_i^*$ 降一荷。两个结果都在上述奇空间。设 $P=K/\lambda_q$。所有生成元在 $\psi$ 及所需的有限阶导数上有定义，因为 $C^{1/2}$ 在各点球谐次数上快于任意幂地衰减。确实 $C$ 的每点次数 $l$ 只读指数级数中阶数至少为 $l$ 的部分，取平方根不改变这一结论。

## 二　两个精确的和式

记 $Q_i=z_i\partial_{z_i}-\bar z_i\partial_{\bar z_i}$，$\mathcal E(f)=\sum_{i\sim j}|f_i-f_j|^2$，横边只计一次。由 $[D_i,D_j^*]=2\mathbf1_{i=j}Q_i$，平移不变性给
$$
          \|v_-(f)\|^2-\|v_+(f)\|^2
                        =2x\sum_i|f_i|^2.                          \tag{2}
$$
另有
$$
 \boxed{\quad
  \langle v_-,(1-P)v_-\rangle+\langle v_+,(1-P)v_+\rangle
                                      \le2\beta\mathcal E(f).
 \quad}                                                              \tag{3}
$$

事实上写 $R=\sum f_i R_i$，$S$ 同理，置
$d\nu=\lambda_q^{-1}e^W|C^{1/2}\psi|^2d\sigma$，$d\sigma$ 为截面球面乘积先验。这是概率。$R$ 与 $C^{1/2}$ 对易，故
$$
 \begin{aligned}
 2\langle R\psi,(1-P)R\psi\rangle
    &=-\lambda_q^{-1}\langle\psi,[R,[R,K]]\psi\rangle\\
    &=\nu\left[-R^2W-(RW)^2\right].
 \end{aligned}
$$
对 $S$ 同样计算。将两式相加，左边就是 (3) 左侧。右边两项平方都扣去，而
$$
       -(R^2+S^2)W=\beta\sum_{i\sim j}(f_i-f_j)^2
                     (X_iX_j+Y_iY_j+2U_iU_j)
                      \le 2\beta\mathcal E(f).
$$
这就得到 (3)。重要的是两份二次型各自非负，虽在第 $q-1$ 荷的整个空间未必有 $P\le I$，余轴奇性正好排除了能量较低的部分。

(2) 直接允许复 $f$。对 (3) 也可把实部和虚部分开相加，因为两项各自的矩阵元只依赖位移，在空间反演下为偶，由 Hermite 对称性即为实。取 $f_i=A^{-1/2}e^{\mathrm i p\cdot i}$，使降荷向量的平移特征对应 $p$，反向约定时以 $-p$ 代替。它的平方范数至少为 $2x$。用 (3) 及 Rayleigh 商得到 (1)。当 $p=0$ 时降荷向量非零且达到首值，单重性排除任何其它动量取等号。

不同 $U$ 的坐标向量各自只在其标出的轴反射为奇，故正交。取两根余轴 $U,V$，把两个降荷向量合成为 $(v_-^U+\mathrm i v_-^V)/\sqrt2$，即指定第二平面的荷为 $1$。两实轴的谱测度相同且交叉为零。反过来第二荷为 $1$ 的向量与对 $U$ 反射的像分属不同扇区，取奇部保留能量。因此上述奇空间的上界仍适用。联合扇区的首值及其单重性也直接来自[双点单项式](charge-sum.md#双点单项式)。

## 三　谱权

仍用这个单位平面波。对每个整数 $a\ge0$，
$$
 \begin{aligned}
    0&\le\|v_+\|^2\le
           \frac{2\beta\omega(p)}{1-\exp(-d_{q+1}-d_{q+2})},\\
    2x-2a\beta\omega(p)&\le
                 \langle v_-,P^a v_-\rangle
                         \le 2x+\|v_+\|^2 .
 \end{aligned}                                                       \tag{4}
$$
上式用升荷奇扇区的完整上界，下式用 $0\le1-t^a\le a(1-t)$ 于 $0\le t\le1$。更精确地，$v_-$ 归一化后的谱概率在能量差大于 $h>0$ 处的质量至多
$$
                      \frac{\beta\omega(p)}{x(1-e^{-h})}.
$$
因而当 $x\to x_0>0$，$A\to\infty$，$p\to0$，$a\omega(p)\to0$ 时，(4) 中升荷谱总权趋零、降荷的时间矩趋于 $2x_0$。这里 $d_{q+1}\ge E_q/q\ge j(x)/x$，$j$ 是[单步偏移的凸共轭](density-energy.md#一扇区和横截面的拼接)，正密度处严格正。若化学势只加到第一平面，降荷时间矩再乘 $e^{-a\mu}$。若另一平面以相同化学势加权，刚才指定第二荷为 $1$ 的组合保留 (4) 原值。

还有变密度的版本。只须 $q\ge1$，$0<x\le1$，
$$
                \omega(p)=o(x^2),\qquad a\omega(p)=o(x),
$$
就有 $\|v_+\|^2=o(x)$，$\langle v_-,P^a v_-\rangle\sim2x$。这是因为 $j(x)\ge c_\beta x^2$。例如 $q/L\to\infty$，$q\le L^2$，$p$ 为第一非零动量、$a=o(q)$ 即可。以上为有限图和式的直接极限，不需事先构造正荷背景的无限体积态。

## 四　同时计入转动重数和横动量

令 $D_N(q)=\binom{q+N-1}{N-1}-\binom{q+N-3}{N-1}$，不足阶的二项式按零。对任意正整数 $a$，
$$
 \begin{aligned}
  \operatorname{Tr}(K/\lambda_0)^a\ \ge\
   &\sum_{q\ge0} D_N(q)e^{-aE_q}\\
   &+\frac{1}{3\binom N2}\sum_{q\ge1} D_N(q)e^{-aE_q}
                   \sum_{p\ne0}
           \left(1-\frac{\beta A\omega(p)}q\right)_+^a .
 \end{aligned}                                                        \tag{5}
$$
特别地，第二行的动量和在 $q/a\ge C_\beta$ 时至少为
$c_\beta\min(A,q/a)$。确实只留 $\beta A\omega(p)/q\le1/(2a)$，各项至少为 $1/2$。把动量写成 $2\pi k/L$，取 $0<|k|_\infty\le c_\beta\min(L,\sqrt{q/a})$ 即可，极小截面也可直接取第一非零动量并增大 $C_\beta$。

给出重数论证。$\psi$ 在共同 $\mathrm O(N)$ 作用下张成一份 $q$ 阶球谐空间 $\mathcal H_q$。确实先在原转移上取 $z_v^q\psi_0^{\rm orig}$，其中 $v$ 是任一点，$\psi_0^{\rm orig}$ 是不变真空。投影到特征值 $\lambda_q$ 后是非零的第 $q$ 荷首向量倍数，因为角频率平移后与该首向量内积严格为正。乘真空、投影及转到 $K$ 的三步均与共同正交作用交织。球谐空间不可约，故这个非零映射在整份球谐上单射。

这里也可直接看球谐事实。固定北极的稳定群下不变的齐次调和多项式由北极值唯一决定，把多项式按轴坐标和垂直半径平方展开，Laplace 方程逐次确定各系数即可。故任一非零不变子空间只要在某点有非零值，对其稳定群平均就含该点的取值代表。其旋转张成全部空间。维数用齐次多项式空间减去低两阶的维数，因 Laplace 算子在单项式阶乘内积下的伴随是乘 $|s|^2$，为单射。不同 $q$ 的首向量空间按特征值正交，均在零动量，给出 (5) 第一行。

现在固定非零动量 $p$，只考虑 $1-\beta A\omega(p)/q>0$。取 (1) 的降荷试验向量在某个特征值
$$
                 \lambda\ge\lambda_q(1-\beta A\omega(p)/q)
$$
上的非零投影，记其共同旋转张成为 $W_{q,p}$。这样的正特征值由紧性和 Rayleigh 商存在。记 $\mathfrak g$ 为复化的反对称矩阵空间。将 $\mathcal H_q$ 中的向量在截面逐点施以同一个 $G\in\mathfrak g$ 的旋转微分乘动量波再求和，随后投影到 $W_{q,p}$，给出非零交织映射
$$
    \mathcal H_q\otimes\mathfrak g\longrightarrow W_{q,p},
                 \qquad \mathcal H_q\longrightarrow
                                     W_{q,p}\otimes\mathfrak g^* .
$$
第二个箭头为第一个的等价写法。其单射性说明 $\dim W_{q,p}\ge D_N(q)/\binom N2$。第一个箭头的像是全部 $W_{q,p}$，故该空间中的第一平面荷绝对值最多为 $q+1$。因而 $q'\ge q+3$ 时，用来生成 $W_{q',p}$ 的向量属于第 $q'-1$ 荷，与 $W_{q,p}$ 正交。后者旋转不变，故两个空间正交。每个动量下将 $q$ 按模三分组，每组内都可相加，取三组下界的平均即得 (5)。

(5) 未估计零荷的其它激发。它在 $q\gg a$ 的区段比单列每个荷的首值多一份动量计数，仍没有给出临界时各 $E_q$ 所需的一致下界。
