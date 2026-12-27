# 每个格胞势的全部非衰减方向

**固定共形聚点上的结论，待复核。** 用[根梯度与整格势](letter.md)和[真实球能量读数](label.md)。不要求略过正中心子格。内部群取两色带符号置换，空间群取完整立方群，二者之积记为 $B$。记 $\mathcal S^B$ 为不变测试，$\mathcal E_\lambda=E_\lambda^B$。取[真实重块的局部输入](../relative/step.md#局部输入)，特别是 $\Delta>1/2$。本页在**取根梯度以前**证明一个谱展开。

## 结论

置 $\gamma_\lambda=b^{3-\lambda}$。对每个 $\lambda\le3$ 有连续线性映射 $U_\lambda:\mathcal E_\lambda\to\mathcal S^B$，满足
$$
 \begin{aligned}
      J_\mu U_\lambda&=\delta_{\mu\lambda}\operatorname{id}
                                     &&(\mu,\lambda\le3),\\
      \mathcal P U_\lambda&=\gamma_\lambda U_\lambda,\qquad
      J_\lambda\mathcal P=\gamma_\lambda J_\lambda,\\
      \left|\mathcal P^k F-
             \sum_{\lambda\le3}\gamma_\lambda^k U_\lambda J_\lambda F
      \right|_m&\le C_m e^{-\epsilon k}|F|_{M_m}
                                     &&(F\in\mathcal S^B).
 \end{aligned}                                                        \tag{1}
$$
$M_m$ 有限，$\epsilon>0$ 依赖基场和固定通道。$\lambda=0$ 为常数，$U_0$ 取常数提升。因而居中势在单位圆上只有特征值一，半单，恰由真实能量三的 $B$ 不变层标记。这里允许该层为零。由同一估计，去掉这些有限秩项后，对应的 Neumann 级数在 $|z|>e^{-\epsilon}$ 给连续预解。

### 低能读数在一步下封闭

[偶层下界](../stress/fusion.md#只假定共形子列时)给非真空偶能量至少 $2\Delta>1$。能量不超过三的 $B$ 不变部分均为空间标量初级态。用[自旋界、立方群与散度](../isolation/resonance.md)的证明即可，内部群只需包含半周转动。低能自旋一、二、三均无立方不变量。若标量是后裔，只能由能量至多二的矢量取散度。该矢量为初级，能量至少二且等号时散度为零。这里没有把有限内部群的不变量全都认成 $O(2)$ 不变量。

对一个局部字母测试及任意固定平移 $\tau_j$，$J_\lambda(\tau_j F)$ 在初级部分的投影与 $J_\lambda(F)$ 相同。确实在足够大的外球展开平移，变化量均由正次的平移生成元给出，与初级态正交。可先在严格内支的磁点词上用[有缓冲的局部平移](../stress/radial.md#两个任意径向态的分离配对)，再于普通二阶逼近 $\bar F$。字母平移在 $\bar F$ 上就是物理平移。由[反向测试 (4)](label.md#从一格字母读到全部有限能带)及整块求和保持 $B$ 不变性，得
$$
       J_\lambda\mathcal P F
         =b^{-\lambda}\sum_{j\in J_b}J_\lambda(\tau_j F)
         =\gamma_\lambda J_\lambda(F),\qquad \lambda\le3.            \tag{2}
$$
柱函数稠密给全 $\mathcal S^B$。因此
$\mathcal N=\mathcal S^B\cap\bigcap_{\lambda\le3}\ker J_\lambda$
向前不变。以下只对 $\mathcal N$ 求收缩，免去对非零能带在移动格点上的求积。

## 真实字母和局部物理变量的两种传播

沿用 $\mathcal R H,I(V),G$ 的[定义及收缩](label.md#在真磁场上实现固定字母)。写 $H_{s,x}$ 为先把物理变量 $H$ 的支撑缩放 $s$ 再平移 $x$，$\mathsf Q_D$ 为给定球 $D$ 的球面芽取条件期望。对局部二阶变量有真实的 $L^2(q)$ 等式
$$
   \mathcal P\mathcal R H
        =\sum_{j\in J_b}\mathcal R H_{1/b,j/b},\qquad
                \mathcal P I(V)=I(GV).                              \tag{3}
$$
第一式先给定细表再给定粗表，固定核 (1) 使后一步回到相同的物理实现。第二式对任一粗柱测试配对，给定真磁场后将一个细字母的概率 $W_c$ 换成 $V_c$。若该位未被读，因 $\sum V_c=0$ 贡献为零。其余只改变中心的一枚输出概率。对整格胞求和正是 $G$。两式都不要求该物理变量可由字母逐样本恢复。

固定 $u_0<u<1/2$ 如[物理实现 (1)](label.md#在真磁场上实现固定字母)。选 $\delta>0$ 充分小。对任意 $x\in[-1/2,1/2]^3$，球 $D(x)=B^{\rm eucl}_\delta(x)$ 至多碰到中心格的输出支撑，碰到时整个闭球严格在 $Q_u$ 内。可取 $2\delta<\min(u-u_0,1/2-u_0)$。若 $H$ 严格支于这只球，则
$$
        \mathcal R(H-\mathsf Q_{D(x)}H)=I(V),\qquad
                      \|V\|_{2,1}\le 2\|H\|_2 .                     \tag{4}
$$
无相碰时 $V=0$，因为球面芽分隔内外。相碰时设 $H'=H-\mathsf Q_{D(x)}H$，取固定群不变概率 $p_c$，令 $V_c=H'(W_c-p_c)$。逐样本和为零且支在 $Q_u$。和任意字母柱函数配对，把给定物理场的根概率 $W_c$ 换成常数 $p_c$ 的那项为零，因为余下全部字母都在球外。这说明 (4)，其中用到 $\|H'\|_2\le\|H\|_2$。球面芽本身的变量只在更大开球中使用，故支撑有余量。

## 先取一只局部输入

设 $F\in\mathcal N$ 支在 $B_r$，$R=C(r+1)$ 足够大以包住 $\bar F$。记 $N=b^k$，取 $k_0$ 为使 $R/N<\delta/2$ 的最小正整数。对 $k\ge k_0$，定义
$$
      H_{k,i}=(\bar F)_{1/N,i/N},\qquad
      H'_{k,i}=\mathsf Q_{D(i/N)} H_{k,i},\qquad
      T_k=\sum_{i\in J_N}\mathcal R H'_{k,i}.
$$
设 $\alpha>3$ 小于或等于超过三的首个能量。因 $J_{\le3}F=0$，同心嵌入给出
$$
      \|H'_{k,i}\|_2\le (R/(N\delta))^\alpha\|F\|_2,\qquad
      \|T_k\|_2\le C R^\alpha b^{-(\alpha-3)k}\|F\|_2 .             \tag{5}
$$
下面构造支在 $Q_u$ 的等变有符号核 $V_k$ 使
$$
 \begin{aligned}
        \mathcal P^k F&=T_k+I(V_k),\\
        \|V_{k_0}\|_{2,1}&\le C b^{3k_0}\|F\|_2,\\
        V_{k+1}&=G V_k+W_k,\qquad
        \|W_k\|_{2,1}\le C_b R^\alpha b^{-(\alpha-3)k}\|F\|_2.
 \end{aligned}                                                       \tag{6}
$$

**第一步。** 在[整格胞求和 (1)](letter.md#梯度和反向条件期望)展开 $k_0$ 层，给定真磁场，从最细字母逐层生成终端字母。每一项 $\tau_i F$ 只读半径 $R/N$ 内的细格胞。在中心粗格之外，各终端输出读到的最细格胞全部支在相应的 $Q_{u_0}$ 平移中，故与该项所读的细位没有重叠。给定真磁场，$\tau_iF$ 与所有非中心终端字母共用的私有数为空。它与中心输出 $Y_0$ 的偏差精确为 $I(V^{(i)})$，其中
$$
       V^{(i)}_c
          =E[(\tau_i F)(A^0)\mathbf1_{\{Y_0=c\}}\mid\Phi]
                          - H_{k_0,i} W_c .
$$
若未共用输入，偏差为零。否则 $\tau_i F$ 读到的物理区域在 $Q_u$ 中，且 $\|V^{(i)}\|_{2,1}\le2\|F\|_2$。由条件独立性，给定全部终端字母的该项等于 $\mathcal R H_{k_0,i}+I(V^{(i)})$。再作 (4)，求和即得 (6) 前两行。各个位的核不必分别等变，整格胞和等变，或者按 $B$ 作平均。

**归纳步。** 对 $i\in J_N$、$j\in J_b$，球 $D(i/N)$ 缩放 $1/b$ 并平移 $j/b$ 后与
$D(x')$ 同心，$x'=(i+Nj)/(Nb)$，半径为 $\delta/b$。由球芽分隔，将 $(H'_{k,i})_{1/b,j/b}$ 再给定较大球芽，正是 $H'_{k+1,i+Nj}$。因此对前者应用 (4)，再按 (3) 求和，得
$$
       \mathcal P T_k-T_{k+1}=I(W_k),\qquad
                   \|W_k\|_{2,1}\le 2 b^3\sum_i\|H'_{k,i}\|_2 .
$$
这里付的是**已经投到小球面芽以后的范数**。用 (5) 即得 (6) 的最后一行。所有中心相加恰覆盖 $J_{Nb}$ 一次。每一步同样可将 $W_k$ 群平均。

由[等变核收缩 (2)](label.md#在真磁场上实现固定字母)及 (6)，取
$\epsilon_0<\min\{-\log\rho,(\alpha-3)\log b\}$ 的任意正数，得
$$
                  \|\mathcal P^k F\|_2
                    \le C(1+r)^C e^{-\epsilon_0 k}\|F\|_2 .          \tag{7}
$$
用到 $b^{k_0}\le C_b(1+r)$、$\|I(V)\|_2\le C_\kappa\|V\|_{2,1}$。在 $k<k_0$ 时用 $\|\mathcal P^k\|_{2\to2}\le b^{3k}$ 并增大多项式的次数。

## 全部层权与右特征映射

任意 $F\in\mathcal N$ 可按柱函数分解成同在 $\mathcal N$ 中的层。具体地，联合映射 $J_{\le3}$ 有取值于有限半径柱函数空间的线性右逆 $B_0$，因[满射 (4)](label.md#从一格字母读到全部有限能带)、柱函数稠密及目标有限维。可取群不变、常数按常数提升。在第 $r$ 层 $F_r$ 上用 $F_r-B_0 J_{\le3}F_r$，半径至多 $r+C$，二阶费用至多 $C(1+r)^3\|F_r\|_2$。改动的总和为零。因而 (7) 给
$\|\mathcal P^k F\|_2\le Ce^{-\epsilon_0 k}|F|_{M}$。

对任一 $n$，由[反向预测 (1)](../relative/reverse.md#测试空间及结论)及逐格求和，有粗界
$$
                    |\mathcal P^k F|_n
                        \le C_n b^{(3n+9)k}|F|_{3n+6}.
$$
若直接把此界与 (7) 插值，收不回所有层权。为此改用[反向预测的空间尾 (5)](../relative/reverse.md#固定输入的空间层尾)。对 $\tau_i F_r$，其初始半径至多 $r+N$，终端半径至多 $r+3$。原柱函数仍有
$\|\tau_i F_r\|_\infty=\|F_r\|_\infty\le e^{C(1+r)^3}\|F_r\|_2$，
费用与 $N$ 无关。故每一项 $\mathcal L^k\tau_i F_r$ 在半径 $l\ge C'(1+r)^3$ 以外的二阶层至多 $Ce^{-c l}\|F_r\|_2$，以内用二阶收缩。由此
$$
                 |\mathcal P^k F|_n\le C_n b^{3k}|F|_{3n+6}.
$$
对任意整数 $s>1$ 逐层插值得
$|V|_m\le C\|V\|_2^{1-1/s}|V|_{(m+2)s}^{1/s}$。
固定 $s$ 充分大，即得 $\mathcal P^k$ 在 $\mathcal N$ 上 (1) 所需的共同指数衰减。

最后对 $a\in\mathcal E_\lambda$ 取 $F=B_0 a$，这里其余低能槽均为零。由 (2)，$Z=(\mathcal P-\gamma_\lambda)F\in\mathcal N$。令
$$
                U_\lambda a
                   =F+\sum_{k\ge0}\gamma_\lambda^{-k-1}\mathcal P^k Z.
$$
各层权收敛，直接相减得右特征方程。若换提升，差在 $\mathcal N$ 中且不衰减，只能为零。对一般 $F$ 扣除这些低能项后余下在 $\mathcal N$ 中，(1) 得证。

## 传到根方向时保留什么

由[梯度商 (3)](letter.md#梯度和反向条件期望)，对任意 $F\in\mathcal S^B$，
$$
       L^k\partial F
         = \sum_{0<\lambda\le3}\gamma_\lambda^k
                          \partial U_\lambda J_\lambda F
                         +O_{L^2(q)}(e^{-\epsilon k}|F|_M).           \tag{8}
$$
因此 $\partial U_\lambda J_\lambda F$ 在每个低能量上都只依赖 $\partial F$，分别取最大幂的极限再依次扣除即可。这里并未证明 $\partial U_\lambda$ 单射。单位特征空间恰是 $\partial U_3\mathcal E_3$，可以线性嵌入 $\mathcal E_3$，例如取 $\ker(\partial U_3)$ 的正交补。不能据此断言每个势提升的 $J_3$ 都给同一个物理方向。
