# 后验张量的总变差与观测精度微分

**研究推导，待复核。** 设三维非高斯标度协变磁场的磁维数为 $\Delta$，$1<q=2\Delta<3/2$，令 $\beta=3-q$。在单位尺度取强度有界的磁场加白噪声，给定整张实际观测 $Y$。采用[整表的局部 Fock 估计](../exit/fock.md#结论)及其[白噪声版本](../exit/sphere.md#整张表的局部矩)。已共形时只需径向反射的前一版本再按后一版本取极限，尚未共形时可用[标准柱曲率](../exit/pinning.md)。本页先建立两项不付白噪声维数的估计。后文把它们用于[从平坦报告传到球面](flat.md)。

## 任意有限组单位盒

每个 $D$ 是半径有固定上界的球内的可测集，$\mathcal H_D=L^2(D;\mathbb R^2)$。取 $X_D$ 为磁场乘任意一致有界的可测函数在一组正交坐标上的信号，不加噪声。允许不同标签使用不同坐标系和不同有界乘子。先只取有限个坐标。记 $\mu$ 是给定 $Y$ 的后验，$X'$ 为同一后验的独立副本，置
$$
       g_D(a)=\mathbb E_{\mu\otimes\mu}
                       e^{a\langle X_D,X_D'\rangle},\qquad a>0 .
$$
则 $\mathbb E\sqrt{g_D(a)}\le C_a$。确实 $Y$ 可从整空间一个固定倍强度的白噪声降级，条件期望的 Fock 范数经降级只减。目标方向可先按单位正交坐标作完备投影，再施行有界乘子。乘子的范数至多为 $C$ 时，各阶张量至多付 $C$ 的相应次幂，因而只须将补充剂量乘 $C^2$。对球面上固定半径内的目标同样成立，选取中心立体投影图即可。常数均不依赖测量区域的总体积。

对任意 $k$ 枚这样的标签 $D_i$ 和任意 $0\le\nu\le\mu$，写 $\delta=\nu(1)$。有
$$
  \boxed{\quad
   \left\|\int\bigotimes_{i=1}^k X_{D_i}\,d\nu\right\|_{\rm HS}
       \le \delta^{1-1/m}
            \left(\frac{Ckm}a\right)^{k/2}
           \prod_{i=1}^k \big(2g_{D_i}(a)\big)^{1/(2km)}
             \qquad(m\ge 2\text{ 为偶数}).
       \quad}                                                       \tag{1}
$$
把左侧平方写成两副本的 $k$ 枚内积的积分。先按 $\nu\otimes\nu$ 用 $m$ 阶 Hölder 并将高阶项改在 $\mu\otimes\mu$ 下积分，再对 $k$ 枚内积用 Hölder。每一内积的 $km$ 阶矩由 $(km)!a^{-km}g_D(a)$ 控制，因指数级数各次期望都是矩张量的平方范数。开方即得。取 $m$ 足够大给任意固定阶的普通矩界。也可对每个给定 $Y$ 取偶数
$$
       m\asymp 1+|\log\delta|+\sum_i\log g_{D_i}(a).
$$
于是 (1) 右侧至多
$C_k\delta a^{-k/2}(1+|\log\delta|+\sum_i\log g_{D_i}(a))^{k/2}$。
零质量时直接用零。取任意有限角块后有共同界，故完整张量也有 Hilbert 实现。这是对条件期望的断言，未把单份磁信号当作平方可积函数。

若所有标签支撑分居两个集合 $A,B$，记
$$
 d(Y)=\|\mu_{A,B}-\mu_A\otimes\mu_B\|_{\rm TV},
     \qquad \bar d=\mathbb E d(Y).
$$
这里总变差取事件差的上确界。用 $\mu_A\otimes\mu_B$ 取代 $\mu_{A,B}$ 的矩张量，差记为 $\mathcal E$。 差测度的正负部分质量均为 $d(Y)$，并分别受两份概率测度支配。各标签在两份测度中有相同的单侧后验，故两次使用 (1) 即得
$$
  \boxed{\begin{split}
   \|\mathcal E\|_{\rm HS}
       &\le C_k a^{-k/2}d(Y)
            \big(1+|\log d(Y)|+\textstyle\sum_i\log g_{D_i}(a)\big)^{k/2},\\
   \big\|\|\mathcal E\|_{\rm HS}\big\|_p
       &\le C_{k,p}\bar d^{1/(2p)}\qquad(1\le p<\infty).
  \end{split}}                                                      \tag{2}
$$
第二行取 $a=1$ 后用 Cauchy 和固定阶对数矩，$d|\log d|^{k/2}\le C_k\sqrt d$。特别，$k=2$ 给两个区域之间任意一对单位球的后验协方差块在 Hilbert–Schmidt 范数中的估计，允许看完报告再选择左右方向。并不要求同时在 $A\cup B$ 上有全域密度界。

## 一次改变量只添一对坐标

令信号为有限维，端点为 $U=X_{D_-},V=X_{D_+}$ 中两份有限坐标。按某一族互相独立的高斯通道读 $Y$，各通道给定真场后只取自己的信号。关于一个非负附加精度 $\tau$，同时读若干批
$$
       \sqrt{\tau c_D}\,X_D+Z_D,\qquad c_D\ge0 .
$$
固定的原报告可以包含同一信号，甚至可以是全白噪声。用 $\langle\cdot\rangle$ 表以当前 $Y$ 为条件的副本平均。考虑
$$
       F(\tau)=\mathbb E_\tau
                 \|\operatorname{Cov}(U,V\mid Y)\|_{\rm HS}^2.
$$
次高斯磁窗使以下各有限次微分有效。更一般地，设 $P$ 是 $n$ 份副本的一个多项式读数。定义
$$
 \boxed{\quad
 \mathcal D_D P=P\bigg(
       \sum_{1\le i<j\le n}X_D^{(i)}\cdot X_D^{(j)}
        -(n-1)\sum_{i=1}^{n}X_D^{(i)}\cdot X_D^{(n+1)}
        +\binom n2 X_D^{(n+1)}\cdot X_D^{(n+2)}
                           \bigg).
 \quad}                                                             \tag{3}
$$
则
$$
       \frac d{d\tau}\mathbb E_\tau\langle P\rangle
              =\sum_D c_D\,\mathbb E_\tau\langle\mathcal D_D P\rangle .
                                                                    \tag{4}
$$
只需对分离积 $P=\prod_i P_i(\Phi^{(i)})$ 证明。改用布朗报告 $Y_{D,\tau}=\tau\sqrt{c_D}X_D+B_{D,\tau}$，每个 $\langle P_i\rangle$ 的创新微分系数是 $\sqrt{c_D}\operatorname{Cov}(P_i,X_D\mid Y)$。对这些鞅乘积用 Itô 公式，逐对展开两项条件协方差，得到的系数为 $1,-(n-1),\binom n2$，正是 (3)。
有限表可先对鞅停时，再用各副本无条件矩与 Hölder 取极限。条件矩在 $\tau$ 上的连续性由同一鞅表示给出，故 (4) 对所有 $\tau\ge0$ 成立，在零点为右导数。可以反复使用 (4)。

取四份副本，记
$$
 P_0=\tfrac14
   \big((U^{(1)}-U^{(2)})\cdot(U^{(3)}-U^{(4)})\big)
   \big((V^{(1)}-V^{(2)})\cdot(V^{(3)}-V^{(4)})\big).
$$
则 $F(\tau)=\mathbb E_\tau\langle P_0\rangle$。对 $j$ 个标签取
$P_j=\mathcal D_{D_j}\cdots\mathcal D_{D_1}P_0$，每步允许增加两份副本。每个展开项中，**任一求和的坐标都恰好连接两份不同的副本**。故给定 $Y$ 后，积分每份副本得到各自的矩张量，整个缩并的绝对值至多为各自 Hilbert–Schmidt 范数的乘积。事实上可逐次并入一份副本，与已合并的张量同时缩并两者间的全部指标，单步由矩阵 Cauchy 即得。由 (1) 和 Hölder，
$$
            |\mathbb E_\tau\langle P_j\rangle|\le C_j,\qquad
            |F^{(j)}(\tau)|\le C_j\left(\sum_D c_D\right)^j          \tag{5}
$$
只要实际总观测可由有界倍的单位白噪声降级即可。无需给信号本身的欧氏长度任何上界。

## 有空环时的消去

对一组固定标签，若能将端点和插入标签分为两侧，$U,V$ 分居两侧，各标签全部落在其中一侧，则
$$
            \left|\mathbb E_\tau\langle P_j\rangle\right|
                               \le C_j\bar d^{1/4}.                 \tag{6}
$$
$\bar d$ 是给定当前报告后这两侧记录的平均条件总变差。为证 (6)，对给定 $Y$ 的各副本依次把后验换成两侧边缘积。每步费用由 (2) 在 $p=2$ 与其余副本的任意固定高矩控制。全部换完后和恰为零。确实可将该两侧边缘积当作新的先验，再给每个 $D_i$ 独立增精度。因每一观测只在一侧，后验始终为积，故 $F$ 关于这些新精度的混合导数为零。在精度零点按 (3)–(4) 逐次求导正是所需代数式。也可将同一标签分成几份不同的通道。

重要的是 (6) 只对固定 $j$ 枚位置使用一个间隙。选位置之后才选间隙，各阶的间隙可以不同。任意高但固定的阶数都不需在报告的全体白噪声坐标上付计数代价。
