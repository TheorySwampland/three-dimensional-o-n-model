# 有界模扰动以及截断极限的相对熵

**算子推导，待复核。** 为在三球面的半球上使用实际欧氏测度，记录所需的 Araki 扰动公式和截断步骤。设 $M$ 是有循环分离单位向量 $\Omega$ 的 von Neumann 代数，真空态记为 $\omega$，$K=\log\Delta_\Omega$，$J$ 是模共轭。对实参数时间用 $\Delta_\Omega^{it}$。以下相对熵用
$$
    D_M(\xi\Vert\Omega)
           =-\langle\xi,\log\Delta_{\Omega|\xi}\xi\rangle
$$
的次序，$\Delta_{\eta|\xi}$ 是相对 Tomita 映射 $X\xi\mapsto X^*\eta$ 的模平方。右边是向量态的相对熵。用到相对熵的非负、联合凸和正规态范数下半连续，见[有限读数中的相对熵](../modular/matrix.md)。

## 单个有界扰动

取 $V=V^*\in M$ 有界。则
$$
 \begin{gathered}
      \Psi=e^{(K+V)/2}\Omega,\quad
      Z=\|\Psi\|^2,\qquad \xi=\Psi/\sqrt Z,\\
      D_M(\xi\Vert\Omega)=\langle\xi,V\xi\rangle-\log Z,\qquad
      D_M(\zeta\Vert\Omega)\ge\langle\zeta,V\zeta\rangle-\log Z
                         \quad(\|\zeta\|=1).
                                                                    \tag{1}
 \end{gathered}
$$
用的是 $M$ 的完整模生成元，公式中没有任何一侧的绝对熵。第一行的向量可由下式取得。$X\in M$，$0\le b\le1/2$，有
$$
 e^{b(K+V)} X\Omega=
   \sum_{n\ge0}\int_{\substack{s_i\ge0\\s_0+\cdots+s_n=b}}
       \Delta_\Omega^{s_0}V\Delta_\Omega^{s_1}V\cdots
                   V\Delta_\Omega^{s_n} X\Omega\, ds_1\cdots ds_n.  \tag{2}
$$

先核对多项乘积的界。对各槽用模群的高斯核平均，暂使其为整解析元。实部非负且实部和不超过 $1/2$ 的复数次幂下，每项向量的范数不超过各槽算子范数之积。确实，在所有实部为零或仅一处为 $1/2$ 时，由模自同构及 $\|\Delta_\Omega^{1/2}Y\Omega\|=\|Y^*\Omega\|$ 即得。沿连接各顶点的复条带递推三线引理，得到整个单纯形。整解析元的有界虚时段在任意实模平移下范数不增大到无穷，满足条带内的有界性。撤去高斯平均时，以统一有界的强星收敛逼近；在各顶点连同全部实模平移的紧段，乘积向量均强收敛。三线引理用于差时先乘一个实移方向衰减、固定点取一的高斯因子，即得单纯形内连同边界的强收敛。由各实幂的闭性，从右起即为真正的乘积。

在 (2) 将单纯形换元到和为一，$b$ 可取复数，$0\le\Re b\le1/2$。范数主项由 $|b|^n\|V\|^n\|X\|/n!$ 控制。虚轴上正是有界扰动的实时间展开。先在左侧用 $K+V$ 的任一有界谱带测试，按边界解析唯一性及连续性即得整个条带。放开测试谱带，右边向量存在，故左边实幂的定义域和等式同时成立。

在 (2) 取 $b=1/2$，由 Tomita 公式将乘积倒序，
$$
  J\Delta_\Omega^{s_0} V\cdots V\Delta_\Omega^{s_n}X\Omega
         =X^*\Delta_\Omega^{s_n}V\cdots V\Delta_\Omega^{s_0}\Omega .
$$
可先对整解析元将各因子移过实幂，再用 $J\Delta_\Omega^{1/2}Y\Omega=Y^*\Omega$。积分给
$$
                 J e^{(K+V)/2}X\Omega=X^*\Psi.                    \tag{3}
$$
$M\Omega$ 是 $e^{(K+V)/2}$ 的图核心。事实上它对 $e^{it(K+V)}$ 保持不变，因 $e^{it(K+V)}e^{-itK}$ 由有界模平移的 Dyson 积分给出，属于 $M$。先以该实时间群高斯平滑任一图向量，得到从普通范数到图范数有界的算子，再以 $M\Omega$ 逼近输入。对这些输入，高斯积分可在图范数中用同一域的有限和逼近。故 (3) 右侧的相对 Tomita 闭包恰为左侧。其像稠密，因而 $\Psi$ 对 $M$ 循环。取 $X=1$ 亦有 $J\Psi=\Psi$，于是 $\Psi$ 同样对 $M'$ 循环，故分离。特别地
$$
                     \log\Delta_{\Psi|\Omega}=K+V .
$$

## 换右向量

对任一循环分离单位向量 $\zeta$，
$$
                    \log\Delta_{\Psi|\zeta}
                         =\log\Delta_{\Omega|\zeta}+V.             \tag{4}
$$
直接在放大代数 $M\otimes M_2$ 的 Hilbert 空间矩阵表示中取对角向量 $\operatorname{diag}(\Omega,\zeta)$，扰动取 $\operatorname{diag}(V,0)$。放大代数从左作用，各矩阵元的 Tomita 映射转置两个指标，并在第 $ij$ 槽用第 $i$ 根向量作左、第 $j$ 根作右，故模平方按槽分解。由 (2)，新对角向量是 $\operatorname{diag}(\Psi,\zeta)$。前式在 $12$ 槽即得 (4)。原对角向量未单位化只引入共同标量，(2)–(3) 不受影响。

令 $\zeta=\xi$，(4) 左边在 $\xi$ 上作用为 $(\log Z)\xi$，立得 (1) 的等式。对于其余循环分离向量，若 $D_M(\zeta\Vert\Omega)$ 有限，则 (4) 可在 $\zeta$ 上作期望差。具体地，两份对数的正部期望均有限，因指数期望分别为 $Z$ 和一。实时间群之差除以 $it$ 强趋 $V$，故左边谱测度的正弦积分除以 $t$ 在 $t\to0$ 时有有限极限。结合正部可积可知负部也可积，确实从零到 $t$ 积分，在负部取 $(1-\cos(tx))/(t^2 |x|)$ 用 Fatou 即得。于是
$$
    D_M(\zeta\Vert \Omega)-D_M(\zeta\Vert\xi)
                           =\langle\zeta,V\zeta\rangle-\log Z .
$$
用非负性得 (1) 后式。任意正规态可与 $\omega$ 作趋于零的混合，得到忠实正规态，在标准空间取其自然锥循环分离代表。对左边用联合凸性上盖，即可送回原态。

## 一列扰动的闭性

设 $V_n=V_n^*\in M$ 各自有界，(1) 记号带下标 $n$。若
$$
       \xi_n\to\xi,\quad Z_n\to Z>0,\qquad
        \langle\xi_n,V_n\xi_n\rangle,\,
        \langle\xi,V_n\xi\rangle\longrightarrow E
$$
分别在 Hilbert 范数及实数中成立，则
$$
               D_M(\xi\Vert\Omega)= E-\log Z .                   \tag{5}
$$
上界由正规态范数下半连续，下界由 (1) 第二式直接以 $\xi$ 测每份 $V_n$，再取极限。这一点允许每份扰动的范数无共同上界，未断言 $K$ 和未截断扰动的形式和一定自伴。

## 改变参考态

另记 $\Omega_W=e^{(K+W)/2}\Omega/\sqrt{Z(W)}$。对 $W,V\in M$ 有界自伴，(4) 给出
$$
 \begin{aligned}
 D_M(\Omega_V\Vert\Omega_W)
     &=\langle\Omega_V,(V-W)\Omega_V\rangle
                                 -\log Z(V)+\log Z(W),\\
                    Z_{\Omega_W}(V)&=Z(W+V)/Z(W),                  \tag{6}
 \end{aligned}
$$
其中 $Z_\eta(V)$ 以单位循环分离向量 $\eta$ 代 $\Omega$。第二式可由变分原理直接验证。由 (1)，对所有忠实正规态 $\rho$ 取 $\rho(V)-D_M(\rho\Vert\omega)$ 的上确界是 $\log Z(V)$，达到的态也忠实。用 (4) 的相对熵差在两份真空间转换即可。有限性也按两个方向转换，因为对数之差为有界算子。

若单位循环分离向量 $\eta_n\to\eta$，极限仍循环分离，则固定有界自伴 $V$ 时
$$
                         Z_{\eta_n}(V)\to Z_\eta(V).               \tag{7}
$$
确实 $M\eta_n$ 上的 Tomita 图在各固定 $X\in M$ 处趋于 $M\eta$ 上的对应图。交换子 $M'$ 给出伴随图的同一逼近，两图经交换坐标及变号正交互补，故图投影强收敛。取第一对角块得 $(1+\Delta_{\eta_n})^{-1}$ 强收敛。模算子无核，故模酉也强收敛。

用 (2) 做同一扰动。各积在纯虚幂顶点由模酉收敛，在有一份 $1/2$ 实幂的顶点，用 $J_{\eta_n}$ 及伴随倒序计算。为核对后者的收敛，对 $X\eta_n$ 有 $\|\Delta_{\eta_n}^{1/2}X\eta_n\|=\|X^*\eta_n\|$，故由谱截止和范数收敛得 $\Delta_{\eta_n}^{1/2}X\eta_n\to\Delta_\eta^{1/2}X\eta$。因此 $J_{\eta_n}$ 在稠密集上强收敛，进而处处强收敛。虚幂移项后的各槽由实模平移共轭而来，强星收敛。仍用 (2) 的三线逼近，或在单纯形重心沿连接两端的条带用 Poisson 积分及支配收敛逐次内插，得 (7)。
