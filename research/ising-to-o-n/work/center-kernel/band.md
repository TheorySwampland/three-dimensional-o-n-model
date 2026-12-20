# 固定中心异常迫使每个长尺度上的平均代价至少按对数上升

## 一　结论

取[真实层边缘](action.md)的有限自由柱，端面距离 $2L$。将 $T$ 按首值归一，设其单射。物理球面转移满足此条件，因为每个单点球谐特征值严格正，层内乘子也严格正。写
$$
 \begin{aligned}
 H&=-\log T,\qquad Z=\langle b,T^{2L}b\rangle,\qquad
 \psi=T^L b/\sqrt Z,\qquad E=\langle\psi,H\psi\rangle,\\
 a_i&=T^{L-i}b/\sqrt Z,\qquad d_i=T^{L+i}b/\sqrt Z,\qquad
                p_i=a_i d_i\qquad(0\le i\le L).
 \end{aligned}
$$
$a_i,d_i$ 在本页表示两个端向量。$X_i$ 表示距中心带符号位置 $i$ 的整层，$X_{\pm i}$ 边缘密度均为 $p_i$。依[真实端点的公式](../center-time/concave.md#真实端点和共同斜率)，
$$
       v_i=\frac{1}{2i}\log\frac{a_i}{d_i},\qquad
         p_i(v_i)=R_i\qquad(i\ge1).
$$
$R_i$ 是中心至该处的平均代价。对 $p_0=\psi^2$ 取一步自耦合配平密度 $\alpha$，即 $\alpha\,T\alpha=p_0$，定义
$$
              v_0=\log\frac{\alpha}{T\alpha},\qquad
              p_0(v_0)=V_0.
$$
$H$ 是算子，下文的 $H_j=R_j-V_0$ 是数。同一模型可令横截面随 $L$ 改变。

取[受控插入](action.md#四读出中心插入) $D$，规定
$$
   T_D(x,y)=T(x,y)D(x,y)=T^{1/2} M T^{1/2},\qquad
   \|D\|_\infty+\|M\|\le C_0 .
$$
若一列柱上有
$$
     |\mathbb E[D(X_0,X_1)-D(X_{-1},X_0)]|\ge c_0>0,
$$
则存在 $c>0$ 和 $j_0$，只需依赖 $C_0,c_0$，使
$$
       \boxed{\qquad      R_j-V_0\ \ge\ c\log j
                   \qquad(j_0\le j\le L). \qquad}                    \tag{1}
$$
本结论不要求事先的端部对数配分上界。对物理自由柱，任一中心沿柱向不平移的局部聚点都给出所需固定测试，见[两层恢复](../ising-ii/prism/layer.md#从两层恢复任意厚度)。下文还将给出每个 $j$ 上不能同时限制在同一频带的异常质量。所有内积使用层先验 $\sigma$。

## 二　用实谱投影校准两种能量读数

记 $\Pi$ 为 $H$ 的谱投影，$\mu(B)=\|\Pi(B)\psi\|^2$ 为单位向量 $\psi$ 的谱测度。对可测集合 $B\subset\mathbb R$，定义中心实读数
$$
          Z_B(X_0)=\frac{(\Pi(B)\psi)(X_0)}{\psi(X_0)} .
$$
它可以有负号，满足 $\mathbb E Z_B=\mathbb E Z_B^2=\mu(B)$。先用半直线 $B=[h,\infty)$，简写为 $Z_h$。有
$$
 \boxed{\begin{aligned}
 \int_{\mathbb R}\mathbb E|\mathbf1_{\{v_i(X_{\pm i})\ge h\}}-Z_h|^2dh
                         &\le R_i-E+1/i &&(i\ge1),\\
 \int_{\mathbb R}\mathbb E|\mathbf1_{\{v_0(X_0)\ge h\}}-Z_h|^2dh
                         &\le E-V_0+2 .
 \end{aligned}}                                                       \tag{2}
$$
这里读数均在原真实路径上，不对不同位置单独另取一份耦合。

对第一行，给定 $X_i=x$ 后，中心读数的条件期望为
$$
     \mathbb E[Z_B\mid X_i=x]
              =\frac{(T^i\Pi(B)\psi)(x)}{d_i(x)}.                    \tag{3}
$$
因 $a_i=\exp(i v_i)\sqrt{p_i}$，可直接对 (3) 使用 Cauchy。全篇指数内的 $i$ 均为层距整数。对称的负侧相同。写 $I_i=\mathbf1_{\{v_i(X_i)\ge h\}}$，则
$$
 \begin{aligned}
 \mathbb E|I_i-Z_h|^2
      &=\Pr(v_i(X_i)\ge h)-\mu([h,\infty))
                     +2\mathbb E[(1-I_i)Z_h],\\
 |\mathbb E[(1-I_i)Z_h]|
      &\le \left(\mathbb E[\mathbf1_{\{v_i<h\}}
                            \exp(-2i(h-v_i))]\right)^{1/2}
             \left(\int_{\lambda\ge h}\exp(-2i(\lambda-h))d\mu(\lambda)
                                                      \right)^{1/2}.
 \end{aligned}
$$
第二行是由 (3) 对 $\langle a_i\mathbf1_{\{v_i<h\}},T^i\Pi([h,\infty))\psi\rangle$ 作 Cauchy。两个根号内的量对 $h$ 的积分均为 $1/(2i)$。而两个尾概率之差的积分为 $p_i(v_i)-E$。$v_i$ 在每个固定柱有界，$E$ 有限，因为 $L\ge1$。再用 Cauchy 即得 (2) 第一行。

在中心使用 Schur 界 $T\preceq M_{\exp(-v_0)}$，由
$T\preceq M_{T\alpha/\alpha}$ 给出。于是
$$
 \begin{aligned}
 \mathbb E|I_0-Z_h|^2
       &=\mu([h,\infty))-\Pr(v_0\ge h)
                   +2\mathbb E[I_0(1-Z_h)],\\
 |\mathbb E[I_0(1-Z_h)]|
       &\le\left(\mathbb E[I_0 e^{h-v_0}]\right)^{1/2}
                   \left(\int_{\lambda<h}e^{\lambda-h}d\mu(\lambda)
                                                    \right)^{1/2}.
 \end{aligned}
$$
这一次将内积写成 $T^{1/2}(\psi I_0)$ 与 $T^{-1/2}\Pi((-\infty,h))\psi$ 的配对，第二个向量由谱截断可定义。两个平方项对 $h$ 的积分各为一，得 (2) 第二行。

## 三　一批共用的频带

对宽度 $w>0$，用平移后的等长区间
$$
            B_l=[s+lw,s+(l+1)w),\quad l\in\mathbb Z
$$
分割实轴。记 $I^a_B=\mathbf1_{\{v_{|a|}(X_a)\in B\}}$。对每个 $j$ 可以选择同一份平移 $s$，使
$$
       \mathcal D=\sum_B\sum_{a=-j,0,j}\mathbb E|I^a_B-Z_B|^2
                        \le \frac{C(H_j+1)}{w}.                     \tag{4}
$$
确实对 $s$ 在 $[0,w)$ 上平均，每个区间误差是两端半直线误差之差。用平方三角界与 (2) 即得。这里用到 $V_0\le E\le R_j$，也可将 (2) 的前两行直接相加估计。

固定 $\delta>0$。对 $B=[h,h+w)$ 置
$$
          S_B=\bigcup_{i=0}^j\{x:v_i(x)\ge h-\delta\}.
$$
令 $\mathcal E_B$ 为两端 $v_j(X_{\pm j})$ 均在 $B$ 内，且 **所有** $-j\le i\le j$ 的 $X_i$ 均落在 $S_B$ 的事件。不同 $B$ 的事件不交。则
$$
  \boxed{\quad
      1-\sum_B\Pr(\mathcal E_B)
                \le C\left(\mathcal D+\sqrt{\mathcal D}
                                  +\frac{1}{e^\delta-1}\right).
       \quad}                                                        \tag{5}
$$
首先，三个带标不完全相同的概率至多 $C\mathcal D$，对 $I^a_B-I^0_B$ 求平方和即可。带标相同时中心已经在 $S_B$ 内。

为处理整侧的其余位置，令 $\psi_B=\Pi(B)\psi$。在 $i\ge1$，由 (3) 及 $p_i/d_i^2=\exp(2i v_i)$，
$$
    \mathbb E\left[
        \mathbf1_{\{v_i(X_i)<h-\delta\}}
                |\mathbb E[Z_B\mid X_i]|^2\right]
              \le e^{-2i\delta}\|\psi_B\|^2 .                      \tag{6}
$$
这是因为 $\|T^i\psi_B\|\le e^{-ih}\|\psi_B\|$。考察 $I^j_B=1$ 且正侧有某处 $v_i(X_i)<h-\delta$ 的事件，按最大的这种 $i$ 分开。第 $i$ 个子事件只读第 $i$ 层及更外侧，故其中 $Z_B$ 可换为 (3) 的条件期望。以 $m_B=\Pr(I^j_B=1)$ 记之，该整个事件的概率至多为
$$
       \mathbb E[I^j_B|I^j_B-Z_B|]
                 +\sum_{i=1}^j e^{-i\delta}\|\psi_B\|\sqrt{m_B}.
$$
这一步对条件期望取绝对值，未假定 $Z_B$ 是事件指示。对 $B$ 求和时两项分别至多为 $\sqrt{\mathcal D}$ 与 $1/(e^\delta-1)$，因为 $\sum_B\|\psi_B\|^2=\sum_B m_B=1$。负侧同样处理，得到 (5)。

## 四　联合保留区域只付固定的谱代价

记 $P_S$ 为乘以集合指示。则有与 $j$ 无关的绝对常数 $C$ 使
$$
            \boxed{\qquad
          \|P_{S_B}TP_{S_B}\|\le C e^{-h+\delta} .
             \qquad}                                                 \tag{7}
$$
单独对 $i=0$ 的集合已由上面的 Schur 界得到。对其余集合，按某个次序将并集分成不交的 $S_i\subset\{v_i\ge h-\delta\}$，$1\le i\le j$。Schur 界给
$$
                    T^{2i}\preceq M_{d_i/a_i}
                                     =M_{\exp(-2i v_i)} .
$$
于是对支在 $S_i$ 内的 $f_i$ 和 $u>0$，
$$
           \|\Pi((-\infty,h-\delta-u])f_i\|^2
                           \le e^{-2iu}\|f_i\|^2.
$$
对支在这些集合之并内的 $f=\sum_i f_i$，用三角及 Cauchy，
$$
 \|\Pi((-\infty,h-\delta-u])f\|^2
          \le \min\{1,(e^{2u}-1)^{-1}\}\,\|f\|^2 .
$$
因此 $f$ 上的 $\langle f,Tf\rangle$ 至多为
$$
       e^{-h+\delta}\left(1+\int_0^\infty e^u
                       \min\{1,(e^{2u}-1)^{-1}\}du\right)\|f\|^2.
$$
这里将谱上的 $e^{-\lambda}$ 超出 $e^{-h+\delta}$ 的部分按水平集积分。积分有限。最后把 $i=0$ 的那部分分开，对 $T^{1/2}f$ 用三角不等式，得到 (7)。

## 五　每个尺度都必须丢失一定质量

记 $D_*=D(X_0,X_1)-D(X_{-1},X_0)$。对每个趋向无穷的 $j\le L$，允许任意选取平移 $s$ 及 $\delta,w$，只要
$$
            w+\delta-2\log j\longrightarrow-\infty .                \tag{8}
$$
则必有
$$
 \boxed{\qquad
        \sum_B |\mathbb E[\mathbf1_{\mathcal E_B}D_*]|
                               \longrightarrow0 .
 \qquad}                                                             \tag{9}
$$
并不需要所选平移满足 (4)。

事实上在正概率事件 $\mathcal E_B$ 下，路径段是正核 $T_B=P_{S_B}TP_{S_B}$、同一端向量 $b_B=a_j\mathbf1_{\{v_j\in B\}}$ 的真实柱。可以把状态空间限制在 $S_B$ 上，核仍为正，算子仍半正定且单射。受控插入常数不增加，因为
$$
  |\langle f,P_{S_B}T_D P_{S_B}g\rangle|
         \le \|M\|\,\langle f,T_B f\rangle^{1/2}
                         \langle g,T_B g\rangle^{1/2}.
$$
此式在平方根的像上定义有界双线性型即可得到相对算子表示。写 $z_B=\Pr(\mathcal E_B)$，则
$$
       \|b_B\|^2\le e^{2j(h+w)}m_B,\qquad
                       \langle b_B,T_B^{2j}b_B\rangle=z_B .
$$

若 (9) 不成立，沿一子列可选取 $B$ 使 $z_B\ge c m_B$ 且 $|\mathbb E[D_*\mid\mathcal E_B]|\ge c$，某个固定 $c>0$。确实 $z_B<c m_B$ 的全部带至多贡献 $2C_0 c$，条件差小于 $c$ 的带总贡献也至多 $c$。将此 $T_B$ 按其首值归一，写归一后端向量的对数矩为 $P_n$。由 (7)，
$$
     P_0-P_{2j}
        =\log\frac{\|b_B\|^2\,\|T_B\|^{2j}}{z_B}
                   \le 2j(w+\delta+\log C)+\log(1/c).
$$
$P_n$ 不增且凸。因而在 $r=j-1$，
$$
 \frac{P_{2j+2r}+P_{2j-2r}-2P_{2j}}{2r}
    \le \frac{j}{j-1}(w+\delta+\log C)+O(1/j).
$$
由 (8)，右侧减去 $2\log r$ 趋向负无穷。故[半步采样](../ising-ii/prism/sampling.md#临界常数)给条件中心交换差趋零，矛盾。

为明确这里用到的范围，原采样判据开头为自由柱取 $r\le j/2$，实际证明只要求 $r<j$。确实相应矩阵元在 $|\Re z|<j$ 解析，对 $|\Re z|\le r$ 由偶凸割线得到指数型上界，所有 $|i+1/2|\le r$ 的实样本仍是真实路径期望。其后在 $[r/3,2r/3]$ 选截断次数所用的半整数也都有效，移线只到 $\pm r$。最后用虚轴弱星收敛及实样本对角取子列，得到在 $-1/2,1/2$ 的极限相同。这里不需要把截断柱的极限识别为原模型的 Gibbs 态，也不需端向量处处正。若只用原来明示的 $r\le j/2$，可将 (8) 换成 $w+\delta-\log j\to-\infty$。

特别地，(8) 可取 $\delta$ 足够大的固定常数，$w=\log j$。若原中心交换差至少为 $c_0$，(9) 迫使 (5) 左端至少为 $c_0/(4C_0)$，对所有充分大 $j\le L$ 一致，因若不一致即可选反例子列。取满足 (4) 的平移并由 (5) 得 $H_j+1\ge c\log j$。增大 $j_0$ 即得 (1)。也可取 $w=2\log j-b_j$，其中 $b_j\to\infty$ 且 $b_j=o(\log j)$。这是每个尺度上保留带宽的说明，(1) 中的常数仍依赖原交换差下界。

上述结论与 $q_L=O(L\log^2 L)$ 并不矛盾。它排除了异常主要靠基准单层代价 $V_0$ 很大、而 $R_j-V_0$ 在某些长尺度上仍很小的情形。若能把 (4) 中 $(H_j+1)/w$ 换成 $(H_j-H_{\lfloor j/2\rfloor}+1)/w$ 的同类界，或另行控制丢失的质量跨尺度累积，才可能进一步改善这个量级。
