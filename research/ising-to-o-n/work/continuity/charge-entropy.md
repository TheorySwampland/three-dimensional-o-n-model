# 固定总荷下的热迹有指数多的贡献

在[降荷旋转](charge-wave.md)的周期截面及转移 $K=C^{1/2}e^W C^{1/2}$ 上取任意有限整数 $N\ge4$，$\beta>0$。在两个正交平面用 $z_1=X+\mathrm iY,\ z_2=U+\mathrm iV$。写 $Q_1,Q_2$ 为两个全层荷，$A=L^2$，$1\le q\le A$ 为整数。按[荷合并](charge-sum.md)，$Q_1+Q_2=q$ 上的首值恰为第一平面第 $q$ 荷的首值 $\lambda_q$，且至少有 $q+1$ 重。记
$$
 E_q=\log(\lambda_0/\lambda_q),\qquad
 x=q/A,\quad e=E_q/A,\quad s=x^2/e,\quad
 \mathcal H_q(a)=\log\operatorname{Tr}_{Q_1+Q_2=q}(K/\lambda_q)^a .
$$
以下为研究证明，待复核。

## 定理

有 $c=c_{\beta,N}>0$ 使对每个整数时间长度 $a\ge1$，
$$
 \boxed{\qquad
     \mathcal H_q(a)\ \ge\
          c\,\frac{q x}{1+a E_q/q}
        \ \ge\ c'\min\{q^2/A,\,(q/a)s\}.
 \qquad}                                                             \tag{1}
$$
另有 $\mathcal H_q(a)\ge\log(q+1)$。特别在正密度 $q/A\to x_0\in(0,1]$ 时，每个固定 $a$ 都有 $\liminf \mathcal H_q(a)/A\ge c_{\beta,N,x_0}/a$，常数与 $a$ 无关。相对于扇区首能量，按面积计的自由能下降量至少为温度平方阶，这里的温度指 $1/a$。

零场、固定平面的 $E_q$ 仍是独立输入。在[临界 Wick 反设](charge-band.md)下，对每个固定 $4/3\le\alpha<2$，令 $q=\lceil L^\alpha\rceil$，则有正下密度的二进尺度子列使
$$
                  \frac{L^2}{q^{3/2}}\,\mathcal H_q(L)
                            \longrightarrow\infty .                  \tag{2}
$$
精确的密度读法见末节。这是在指定总荷的热迹上扣除其首能量后的量。它不直接给真空归一的同一部分的下界，因为还要乘 $e^{-L E_q}$。

## 一　逐块旋转的对数能量

取 $(Q_1,Q_2)=(q,0)$ 的单位首态 $\psi$，亦为 $Q_1=q$ 的单位首态。写 $P=K/\lambda_q$，在总荷 $q$ 内有 $0<P\le1$，这里下界只表示无核。每个位置给定一个角 $\theta_i$，在复二列 $(z_1,z_2)$ 上用同一个固定轴的 $\mathrm{SU}(2)$ 转动，参数为 $\theta_i$，使得在三维伴随作用里转角正是 $\theta_i$。记截面的幺正作用为 $U_\theta$，它与 $C$ 和总荷对易。则
$$
         \boxed{\quad
     \langle U_\theta\psi,(-\log P)U_\theta\psi\rangle
             \le C_\beta\sum_{i\sim j}(\theta_i-\theta_j)^2 .
               \quad}                                                \tag{3}
$$
各横边只计一次。这一步需要对数能量，只有 $1-P$ 的期望上界不足以计入热迹。

记 $W_\theta=U_\theta^*WU_\theta$，$d\nu=e^W|C^{1/2}\psi|^2d\sigma/\lambda_q$，$d\sigma$ 为乘积先验。由 $P\psi=\psi$，
$C^{-1/2}\psi=e^WC^{1/2}\psi/\lambda_q$。因 $e^W$ 有界可逆，$K^{-1}$ 的二次型为 $\|e^{-W/2}C^{-1/2}v\|^2$，这也可在 $\operatorname{Ran}C^{1/2}$ 上用平方配方验证。于是
$$
 \begin{aligned}
   \langle U_\theta\psi,P^{-1}U_\theta\psi\rangle
       &=\nu(e^{W-W_\theta}),\\
   \nu(e^{W_{-\theta}-W})
       &=\langle U_{-\theta}\psi,P U_{-\theta}\psi\rangle\le1 .
 \end{aligned}
$$
每条边只读两角之差，二阶导数一致有界，故
$2W-W_\theta-W_{-\theta}\le C_\beta\sum_{i\sim j}(\theta_i-\theta_j)^2$。
合并后对第一行的谱概率用 Jensen 即得 (3)。

## 二　局部荷的一阶与二阶读数

取伴随旋转的三根轴，记局部自伴生成元为 $J_{i,1},J_{i,2},J_{i,3}$，用 Pauli 矩阵的一半作规范，其中
$$
                  J_{i,3}=(Q_{1,i}-Q_{2,i})/2 .
$$
用 $J_b(g)=\sum_i g_i J_{i,b}$，$\langle\cdot\rangle$ 表示 $\psi$ 上的读数。对实表 $g$，
$$
 \begin{gathered}
   \langle J_3(g)\rangle=\tfrac{x}2\sum_i g_i,\qquad
   \langle J_1(g)\rangle=0,\\
   \langle J_1(g)^2\rangle\le
            C_\beta\left(x\sum_i g_i^2+\frac{x}{e}\mathcal E(g)\right),
             \qquad \mathcal E(g)=\sum_{i\sim j}(g_i-g_j)^2 .          \tag{4}
 \end{gathered}
$$
事实上平移不变性给第一式。$J_1$ 翻转两平面间的一荷，故均值为零。它是[升降算子](charge-wave.md#一在纵边中间作用)在两条余轴 $U,V$ 上的固定线性组合及其伴随。每个升荷向量的模方至多为 $2\beta\mathcal E(g)/(1-e^{-d_{q+1}-d_{q+2}})$，降荷再加 $2x\sum g_i^2$，见该文 (2)–(4)。这里 $d_{q+1}\ge e/x$。还有
$$
                 c_\beta x^2\le e\le C_{\beta,N}x\quad(0<x\le1).      \tag{5}
$$
下界来自[单步共轭](density-energy.md#一扇区和横截面的拼接)。上界只须由凸性比较 $E_A/A$，在 $K$ 中以各点一次谐波 $z_1$ 的乘积试验。单点卷积在一次谐波上的本征值严格正，$|W|\le2\beta A$，真空上界也为 $e^{C_\beta A}$。这就给 (5) 并完成 (4)。

下面给第三轴的一个截断，使其仍可读出一阶主项。在横截面排入 $k\ge1$ 个互不相交的边长 $R$ 方块，$k R^2\ge c_0 A$，$c_0$ 为固定正数。每块取同一份平移来的 $0\le g_j\le1$，支于块内，$\sum_i g_j(i)\ge c_0 R^2$。设 $R^2 e\ge1$。令 $N_i$ 为第 $i$ 点球谐次数算子。可取只依赖 $\beta,N,c_0$ 的常数 $B_0$，令
$$
       \Pi_j=\mathbf1_{\{\sum_{i\text{ 在块 }j}N_i\le B_0R^2\}} .
$$
它与所有局部旋转对易。写 $Z_j=J_3(g_j)$。则每个块都有
$$
  \boxed{\quad
       \langle\Pi_j Z_j\rangle\ge c xR^2,\qquad
       \langle\Pi_j Z_j^2\rangle\le C eR^4 .
   \quad}                                                            \tag{6}
$$

### 截去极高次数

所有 $N_i,Z_j$ 同时对角化。在 $\psi$ 中读取其联合概率。若 $D$ 是一组格点，对任意固定 $t>0$，
$$
             \left\langle e^{t\sum_{i\in D}N_i}\right\rangle
                                      \le \exp(E_q+C_t |D|).         \tag{7}
$$
确实写 $\psi=C^{1/2} e^{W/2}\phi/\sqrt{\lambda_q}$，$\phi$ 是原转移在第 $q$ 荷的单位首向量。修改后各点卷积 $C_i e^{tN_i}$ 有一致有界核，按球谐次数展开即可，见[截断估计](charge-wave.md#一在纵边中间作用)。原卷积逐点有正下界，故取模后每个修改点至多损失固定倍数。以 $|\phi|$ 测原转移，至多为 $\lambda_0$。

置 $Y_j=\sum_{i\text{ 在块 }j}N_i$。逐样本将 $t\sum_j(Y_j-H R^2)_+$ 写成对方块子集的最大值，在指数中以子集和代替，再用 (7)，得到
$$
     t\sum_j\langle(Y_j-H R^2)_+\rangle
                  \le E_q+k\log(1+e^{(C_t-tH)R^2}).
$$
取 $H>C_t/t$。由 $|Z_j|\le Y_j$、平移不变及 $Y_j\mathbf1_{Y_j>2HR^2}\le2(Y_j-HR^2)_+$，
$$
      \langle |Z_j|\mathbf1_{Y_j>2HR^2}\rangle
       \le 2(E_q/k+1)/t\le C eR^2/t .
$$
先由 (5) 选充分大的固定 $t$，再固定 $B_0=2H$，就有 (6) 第一式。

### 截断二阶矩

当 $|\tau_j|\le1$ 时，同一核比较给
$$
    \left\langle\exp\sum_j\tau_j Z_j\right\rangle
               \le\exp\left(E_q+C_\beta R^2\sum_j\tau_j^2\right).     \tag{8}
$$
因为每个被改动点的两平面纯虚角大小相同、符号相反，核的模至多损失 $\exp[\beta(\cosh(\tau_j/2)-1)]$。取独立的 $\tau_j$，密度在 $[-1,1]$ 上正比于 $\exp(-D R^2\tau_j^2)$，常数 $D$ 大于 $2C_\beta+B_0+1$。对每个实数 $z$，$\mathbb E e^{\tau_j z}\ge1$。若 $|z|\le B_0R^2$，配平方给
$$
      \log\mathbb E e^{\tau_j z}\ge
                          z^2/(4D R^2)-C_D ,
$$
因为移动后的峰在 $[-1/2,1/2]$，保留固定比例的高斯积分。平均 (8) 后右边至多 $e^{E_q+C k}$。左边按上述两个界逐样本估计，再用 Jensen 得
$$
      \sum_j\langle\Pi_j Z_j^2\rangle/(4D R^2)\le E_q+C' k .
$$
由平移不变和 $R^2 e\ge1$ 得 (6) 第二式。

## 三　独立小转角和熵

令
$$
             r=a+x/e,\qquad R=\left\lceil\sqrt{B r/x}\right\rceil ,
             \qquad t^2=\epsilon s/r .
$$
$\epsilon>0$ 是充分小常数，$B\ge1$ 是充分大常数，均与尺寸无关。由 (5) 可令 $t\le1$。先设 $R\le L/2$。取边长 $R$ 的方块尽量排满，各块上 $g_j$ 取固定光滑非负内窗的缩放，支于中央半块，另取相同方式缩放的 $0\le f_j\le1$，在 $g_j$ 支撑上为一，离边一层以内为零。于是 $\mathcal E(g_j)+\mathcal E(f_j)\le C$，$k\asymp A/R^2$，且 (6) 的条件成立。所有与窗有关的常数可在选取 $B$ 之前固定。

取独立公平符号 $\sigma_j$，令
$$
          \theta_i=t\sum_j\sigma_j f_j(i)
$$
并沿第二轴转动，得到单位向量 $\psi_\sigma=U_\theta\psi$。以 $\rho$ 为这组向量态的平均。由 (3)，
$$
             a\operatorname{Tr}(\rho(-\log P))
                          \le C_\beta a k t^2\le C_\beta\epsilon k s .
                                                                         \tag{9}
$$
同一块上的自伴读数取 $O_j=\Pi_j J_1(g_j)$。将转动移到读数上，得到
$$
       U_\theta^*O_j U_\theta
           =\Pi_j(\cos t\, J_1(g_j)+\sigma_j\sin t\, Z_j),
$$
可通过第二轴的方向选择这一符号。这只是两列复坐标上的二阶矩阵共轭。因为 $\Pi_j$ 保持荷，在原态中 $\langle\Pi_j J_1(g_j)\rangle=0$。由 (4)、(6)，给定其它任意符号时，当前符号的两种选择满足
$$
 \begin{aligned}
   \mathbb E_+ O_j-\mathbb E_- O_j
          &\ge c\, t xR^2,\\
   \mathbb E_\pm O_j^2
          &\le C\,(xR^2+x/e+t^2 eR^4).
 \end{aligned}                                                        \tag{10}
$$
第二项对和的平方用两倍平方和，不要求 $J_1(g_j),Z_j$ 对易。因而均值差的平方除以上述二阶矩上界，至少为
$$
             c\,\frac{t^2 x^2 R^4}{xR^2+x/e+t^2 eR^4}
                    \ \ge\ c'\,s\,\frac{\epsilon B}{1+\epsilon B}.
                                                                         \tag{11}
$$

说明如何在不假设各块状态独立的条件下把这些下界相加。任取两个有限秩密度矩阵 $\rho_\pm$，记 $\rho(u)$ 为其权重 $(1\pm u)/2$ 的混合，$-1\le u\le1$。若自伴读数 $O$ 的期望差为 $d$，二阶矩都至多为 $M$，则
$$
    S(\rho(0))-\tfrac12 S(\rho_+)-\tfrac12 S(\rho_-)\ge d^2/(8M),
         \qquad S(\rho)=-\operatorname{Tr}\rho\log\rho .
$$
把 $O$ 压到公共支撑，二阶矩只会下降。对 $|u|<1$ 在 $\rho(u)$ 的本征基中写正本征值为 $v_i$，$H=\rho'(u)$。则
$$
  -S''=\sum_{ij}|H_{ij}|^2\frac{\log v_i-\log v_j}{v_i-v_j}
       \ge\sum_{ij}\frac{2|H_{ij}|^2}{v_i+v_j}
       \ge\frac{|\operatorname{Tr}HO|^2}{\operatorname{Tr}\rho(u)O^2}.
$$
重根用导数，等式由 $\log$ 的实轴预解式积分求导，最后一步为 Cauchy。积分到端点即得。对符号表按次序逐个揭示，给定此前符号，将其余全部平均，(10) 仍对两种分支成立。上述熵差望远镜求和到纯态，得到
$$
                  S(\rho)\ge c_* k s\qquad(\epsilon B\ge1)
$$
其中 $c_*>0$ 与 $\epsilon,B$ 无关。

先取 $\epsilon$ 使 (9) 最后一项至多 $c_*ks/2$，再取 $B$ 充分大。按 $\rho$ 的本征基在热迹中只保留相应对角项，对各项用谱 Jensen，再用本征值为权的对数和不等式，
$$
     \mathcal H_q(a)\ge S(\rho)-a\operatorname{Tr}(\rho(-\log P))
                \ge c_*ks/2\ge c\,q s/r .
$$
右端正是 (1)。若 $R>L/2$，则 $q/r$ 有常数上界，$s$ 亦有界，用 $\log(q+1)$ 即够。这一证明只在两个荷的**和**上取迹。不同试验向量的第一平面荷可变。

## 四　临界尺度

固定 $\beta_{\rm ord}$ 或 $\beta_*$，取[能量带 (3)](charge-band.md#结论)的 Wick 反设与其中正的下密度常数 $\sigma$。对任一固定 $4/3\le\alpha<2$、$q=\lceil L^\alpha\rceil$ 及任意 $\epsilon>0$，下密度至少 $\sigma$ 的二进指标满足 $E_q<\epsilon q^{3/2}/L$。代入 (1) 得
$$
    \frac{L^2}{q^{3/2}}\,\mathcal H_q(L)
                   \ge \frac{c\sqrt q}{1+\epsilon\sqrt q}.
$$
故对任意固定门槛，高于此门槛的指标下密度至少为 $\sigma$。取门槛按足够慢的阶梯递增，就得 (2) 以及同一下密度。具体可先为整数门槛 $j$ 选起点，使此后每个前缀上的占比都至少 $\sigma-1/j$，从此起点至下一起点使用这一门槛，之前用的门槛更小。

在 $\alpha=4/3$ 时 (2) 本身弱于已有的 $\log(q+1)$。只有对 $\alpha>4/3$ 才给出超过任意固定倍数对数的增长。反向，只要对某个这样的 $\alpha$，上式左端在上密度严格大于 $1-\sigma$ 的指标上有界，即可排除 Wick 反设。此处未证明热迹的这种上界。

## 五　在一个能量区间中直接计数

记 $N_q(u)$ 为总荷 $q$ 内满足 $\log(\lambda_q/\lambda)\le u$ 的本征值数，按重数。对所有 $1\le q\le A$ 和 $a\ge1$，
$$
 \boxed{\quad
       \log N_q\left(C\,\frac{q}{a(a+x/e)}\right)
                         \ge c\,\frac{q s}{a+x/e}.
       \quad}                                                        \tag{12}
$$
这里 $a$ 可取实数。特别对每个 $0<x_0\le1$，在 $q/A\to x_0$、$q\le A$ 时，对所有充分小的固定 $v>0$ 有
$$
               \liminf_{L\to\infty}\frac{\log N_q(v A)}{A}
                          \ge c_{\beta,N,x_0}\sqrt v .
$$

事实上令 $D$ 为 $-\log P$ 在能量 $[0,C_1 k/a]$ 上的谱投影。对第三节的 $\rho$ 用 (9) 知 $\delta=\operatorname{Tr}[(1-D)\rho]\le C_\beta\epsilon s/C_1$。以 $D$ 和 $1-D$ 为两块，删去交叉项只增加熵，因为这是将 $\rho$ 和它关于 $2D-1$ 的共轭等权平均。低能块的秩至多为 $\operatorname{rank}D$，高能块的秩至多为原来的 $2^k$。因此
$$
         c_*ks\le S(\rho)
              \le\log2+\log\operatorname{rank}D+\delta k\log2 .
$$
选 $C_1$ 充分大，若 $ks\ge4\log2/c_*$ 即得 $\log\operatorname{rank}D\ge c_*ks/2$。其余情形及方块放不下时直接用首态重数。代入 $k\asymp q/(a+x/e)$ 即得 (12)，这里第三节的构造不要求 $a$ 为整数。取 $a$ 为充分大的常数乘 $v^{-1/2}$ 得末一断言。此计数不把单个低能向量的不同小转角当作正交态。
