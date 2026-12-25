# 用实根之积代替响应平方根的行和

**研究推导，待复核。** 对[移动镜面的磁窗检验](../arrival/mirror.md)给出带二荷的一阶带内插入。这里的两端只需能由有限区域上的振幅读数在二阶逼近。在三、四分量下，如果 $b_s/g_s$ 有固定正下界，以下给出无需额外高斯假设的算子估计。去掉这个正下界的一项行和条件也在下面明确列出。

## 设定及条件

用[沿轴重复的背景](ordinary.md)的 $N=3,4$、向外条件、二荷纪录和 $c=b_s/g_s$。带内一对 $Z=z_P\bar z_Q$，其中一端为 $\delta_x/\sqrt{g_s}$，另一端为同胞体积窗，非负，调整归一使
$$
                \langle Z\rangle=1,\qquad
                      \lambda=\langle Z^2\rangle\asymp c .
$$
例如在边长 $s$ 的格胞中任取真点及同胞均匀窗，见[同一八分体](octant.md)。将这项及其反射共轭沿坐标轴交替重复，连续两项的空隙至少 $A s$。总数 $k$ 取偶数，记这些对为 $Z_i=z_{P_i}\bar z_{Q_i}$，$Z_*=\prod_i Z_i$，$L(H)=\langle Z_*H\rangle/\langle Z_*\rangle$。把真腿所在的那一端除以 $\lambda$，另一端不变，得到 $U_i,V_i$，正腿写在前面，$U_i V_i=Z_i/\lambda$。本页的一项充分条件为
$$
  \limsup_{k\to\infty}\frac1k
       \left(\sum_i|L(U_iV_i)-1|
                         +\sum_{i\ne j} L(U_iV_j)\right)\le e(A),
                 \qquad e(A)\longrightarrow0 .                      \tag{1}
$$
固定 $s,A$ 先送 $k$，要求 $e(A)$ 对所取充分大 $s$ 一致。只要 $c\gtrsim1$，则 (1) 对 $N=3,4$ 成立。确实由[普通响应 (1)](ordinary.md#背景与普通响应)及允许重复普通腿的结论，所有异胞项为 $O(W_{ij})$。与[本胞平方根 (3)](ordinary.md#重复一处真点)相同，逐个添加其它背景时，两个异胞项各付 $C W_{ij}$，因而对角也满足 (1)。此时所有分母 $\lambda$ 有正底。对于 $N=4$ 而 $c$ 可趋零时，该文 (3) 已给出对角项，异胞仅剩该文末节的一种接法。

设带内读数
$$
                         D=Z^2/\lambda-1 .
$$
有限支撑振幅多项式 $u,v$ 分别在带的两侧，距插入至少 $A s$，可以用整个该侧所有真自旋在第一平面上的平方幅度或其互补。记 $\xi_-,\xi_+$ 为距插入 $A s$ 的两张界面，$u_0=\mathbb E[u\mid\xi_-],v_0=\mathbb E[v\mid\xi_+]$。若 (1) 成立，则
$$
            |\langle u D v\rangle|
                    \le o_A(1)\|u_0\|_2\|v_0\|_2 .                  \tag{2}
$$
因此两侧任意有界振幅读数也满足同一式，取 $D$ 实部也可。对侧可用不同的振幅多项式，允许外部有限集与次数无统一上界。收敛次序是每个 $A$ 先取 $s$ 充分大，$A$ 再趋无穷。

## 两个端点的振幅多项式

分解 $D=(Z^2/\lambda-Z)+(Z-1)$。第一种中心化取上述 $L,U_i,V_i$。第二种用空背景、$L=\langle\cdot\rangle$，$U_i=z_{P_i}, V_i=\bar z_{Q_i}$，此时 (1) 由普通二点直接得到。两者都要控制重复带中的乘积
$$
                  \left\langle Z_*
                     \prod_{i=1}^k(U_i V_i-1)\,B\right\rangle .      \tag{3}
$$
其中第二种 $Z_*=1$。把第一种的 $H_i=Z_i^2/\lambda$，第二种的 $H_i=Z_i$，则 $\langle H_i\rangle=1$，且每种均有
$$
                         \left\langle\prod_i H_i\right\rangle\ge1.
$$
这是[重复带的反射下界](../slow/pressure.md#两个直接输入)，以 $K$ 为未中心化 $H$ 的带内传递，对 $(K^*K)^{k/2}$ 在真空单位向量上用谱 Jensen。这里带的排列是由同一个带作镜像重复所得，不能将这一行直接用于任意位置表。

在两端各加有限个振幅单项式，其乘积 $B=\prod_{j=1}^l|z_{b_j}|^2$，允许重复。$l$ 及两端区域固定于当前的 $s,A$，不随 $k$ 变化。由[振幅正关联](../../os/vector/cluster.md#振幅单调差与正链权)，
$$
             \left\langle B\prod_i H_i\right\rangle
                  \ge \langle B\rangle\left\langle\prod_i H_i\right\rangle
                  \ge (2/N)^l .                                    \tag{4}
$$
因为给定振幅后，整个定向荷表的角期望非负，随每处第一平面振幅递增。若要用互补块振幅的多项式，先将其改写成 $|z|^2$ 的多项式，取系数绝对值只发生在随后对端项作有限求和时。

把 $U_{k+j}=z_{b_j}, V_{k+j}=\bar z_{b_j}$ 添入槽表。则在 $L$ 下的所有涉及端项的响应之和为 $O_{s,A,l}(1)$。对第一种背景，此处用[普通响应的逐路证明](ordinary.md#背景与普通响应)，把端点作额外的普通腿。外端与任一带的普通二点费用沿带号可和，因在距外端 $n$ 个带以后，费用至多 $C_s(1+n)^{-1-\delta}$。中间每一步仍用同一行和。来自重复真点腿的因子 $\lambda^{-1}$ 在此处可放入依赖 $s$ 的常数，因为只对端项计费。两端互配时也只付同一常数。空背景则只需普通二点本身。

## 根的平均值及几何平均

记 $n=k+l$，取任意 $1\le q_i\le2$，$p_i=1$ 于 $i\le k$，端项处 $1\le p_i\le2$。定义
$$
              P(t)=L\left[\prod_{i=1}^n(1+t p_i U_i/q_i)
                                     e^{\sum_{i=1}^n q_i V_i}\right]
                  =\prod_{i=1}^n(1+t\lambda_i),\qquad\lambda_i\ge0 .
$$
实根性与[固定第一对 (3)](counter.md#每胞一枚随机真点)完全相同。这里 $L$ 只是平衡标签背景的线性泛函，但实稳定逼近在给定标签后仍成立。由 (1) 及端点费用，
$$
                 \sum_i\lambda_i
                  =\sum_{i,j} p_i q_j L(U_i V_j)/q_i
                    \le n+2k e(A)+o_{s,A,l}(k).
$$
另一方面最高系数只保留每一负腿一次的项，由 (4) 和[普通背景分母 (1)](ordinary.md#背景与普通响应)，
$$
             \prod_i\lambda_i
               \ge L\left(\prod_i U_i V_i\right)
               \ge (2/N)^l \exp(-C k A^{-1-\delta/2}).
$$
用 $(1-\sqrt x)^2\le x-1-\log x$，得到
$$
 \begin{aligned}
         |P(-1)|^{1/n}
            &\le\left(\frac1n\sum_i(1-\sqrt{\lambda_i})^2\right)^{1/2}
                \left(\frac1n\sum_i(1+\sqrt{\lambda_i})^2\right)^{1/2}\\
            &\le C\sqrt{e(A)+A^{-1-\delta/2}+o_{s,A,l}(1)} .
 \end{aligned}
$$
这一步以最高系数的下界代替了对数 Hessian 的上界，故不用响应平方根行和。

乘回 $\prod q_i$，所得为 $q$ 的 $n$ 次齐次式。的确选取若干 $U_i$ 时，由荷平衡须从指数中取相同次数的负腿。对每个 $q_i$ 在一和二取差分就读出 $q_1\cdots q_n$ 的系数，因为各指标同时出现已占满次数。这个系数是 $L\prod_i(1-p_iU_iV_i)$。再对端项的 $p_i$ 在一和二取差分，提取 $B$，忽略整体符号并乘回 $\langle Z_*\rangle$，得到
$$
       \limsup_{k\to\infty}
       \left|\left\langle Z_*
                      \prod_{i=1}^k(U_i V_i-1)\,B\right\rangle\right|^{1/k}
                \le C\sqrt{e(A)+A^{-1-\delta/2}} .                 \tag{5}
$$
端项及两次差分的费用至多 $2^{n+l}2^n$ 乘背景分母的上界，与结论相容。

## 回到带的两端

给定靠近左面的有限振幅多项式 $u$，将其投到界面。用 $K$ 表某一种中心化项的带内传递，取起始方向使第一次插入为该项。则 $\langle u_0,(K^*K)^{k/2}u_0\rangle$ 是两端分别为 $u$ 和其共轭反射、内部交替重复的 (3) 的有限线性组合。由 (5) 和谱测度，$\|K u_0\|_2\le C\sqrt{e(A)+A^{-1-\delta/2}}\,\|u_0\|_2$。取右面给出的投影 $v_0$ 作另一向量并对两种中心化项求和，即得 (2)。任一有限支撑振幅读数由多项式作 $L^2$ 逼近，不限支撑时再用条件期望。对固定的 $s,A$，带内插入有界，故逼近可传到 (2)，之后才送尺度。

因此在[移动镜面 (2)–(3)](../arrival/mirror.md#把单侧的偏差保留到两边)中，若用整平面的振幅事件，(2) 所给的矩阵元已足以替换该处用的整带范数。至于从实际余图的二荷异常构造这种振幅事件，仍需两块方向的单调性及相应的相对积分界。本页本身并未把两块都取成二维以外的二荷异常转成同类事件。
