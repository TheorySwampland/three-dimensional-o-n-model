# 单份四维自旋的带噪相对量

沿用[四元数副本](sharpness/quaternion.md)和[不同信噪比](asymmetric.md)的有限图、非负场 $H=L+R$ 及纯虚单位 $a=\mathbf i$。两组场支撑不交。以下消去第二份自旋和高斯背景的公共漂移。只需对一份真实球面自旋作加性高斯观测，既可得到**逐个信噪比的均方误差**，也可单独取一批边的观测强度为零。这里估计的误差是物理角流与端点读数各自预测之差，未把任一预测单独估计为小量。

## 观测与正交方向

内边任选方向，$s_i$ 为物理自旋，$Y_i$ 为其 $\mathbf i$ 坐标。写
$$
  B_e(s)=\sqrt{J_e}\bar s_i s_j,\quad e=ij,\qquad
  B_x(s)=\sqrt{H_x}s_x\quad (H_x>0).
$$
两类指标分开。用标准独立四维高斯 $N_c$ 作观测
$$
                O_c=r_c B_c(s)+N_c,\qquad r_c\ge0 .
$$
噪声独立于自旋。令 $\widehat M=\mathbb E[M\mid O]$，视需要标明增益 $r$。定义
$$
 \begin{aligned}
   C_e&=\sqrt{J_e}(f_i-f_j)\bar s_i a s_j,\qquad
               J_f=\sum_e\operatorname{Re}(\bar C_e\sqrt{J_e}),\\
   {\cal D}_f&=\sum_e J_e(f_i-f_j)^2,\qquad
   Q_f=\sum_e J_e(f_i-f_j)^2\langle T_iT_j-Y_iY_j\rangle .
 \end{aligned}
$$
首式的 $J_f$ 就是物理左乘角流。若所有 $r_c=1$，则
$$
                     \sum_e\mathbb E|\widehat C_e|^2=Q_f.              \tag{1}
$$
这也说明 $0\le Q_f\le\sum J_e(f_i-f_j)^2m_i m_j$。

为证 (1)，在[双份提升](sharpness/quaternion.md#双份提升)中记两份为 $g,h$，$s_i=g_i\bar h_i$。给定 $g,h$，边高斯 $G_e$ 均值为 $B_e(g)+B_e(h)$，场高斯类似。作如下坐标变换，
$$
                 O_e=h_i G_e\bar h_j-\sqrt{J_e},\qquad
                 O_x=G_x\bar h_x-\sqrt{H_x}.
$$
给定 $s,h$ 后这是恰好所需的信号加标准噪声。$s$ 与 $h$ 独立，故 $h$ 也独立于 $(s,O)$。给定 $G,h$ 后，$g$ 的条件律只读 $G$。又 $C_e(s)=h_i C_e(g)\bar h_j$，故
$$
       \widehat C_e(O)=h_i\,\mathbb E[C_e(g)\mid G]\,\bar h_j .
$$
取模平方用[伴随矩 (1)](sharpness/quaternion.md#伴随矩与插入一条边)即得。这个等式涉及整个观测，而非逐边分别预测。

## 无积分的预测误差

令 $f$ 在左端取零、右端取一，$P=-\sum_x R_xY_x$。写
$$
   A_x=\sqrt{H_x}\,a s_x\ \ (x\in\operatorname{supp}R),\qquad
   S_r=\mathbb E\left[P+\sum_{x\in\operatorname{supp}R}r_x A_x\cdot N_x
                                           \,\middle|\, O\right] .
$$
若 $0\le r_c\le1$，所有 $f_i\ne f_j$ 的内边另有 $r_e<1$，则
$$
 \boxed{\quad
   \mathbb E(S_r-\widehat J_f)^2\le
    \sum_{e=ij:\, f_i\ne f_j}
       \frac{r_e^2}{1-r_e^2}\,J_e(f_i-f_j)^2
                     \langle T_iT_j-Y_iY_j\rangle .
 \quad}                                                               \tag{2}
$$
特别地，若不观测场点，则 $S_r=\widehat P$，同一个端点读数适用于所有过渡。若 $f$ 在两端都为零，(2) 以 $S_r=0$ 成立，即直接估计物理角流的条件期望。任意不观测的边在右侧代价为零。

**证明。** 在真实自旋上作 $s_i\mapsto e^{tf_i a}s_i$。指数的导数为 $P-J_f$，内边信号导数为 $-C_e$，右端信号导数为 $A_x$。对光滑有界测试 $\varphi(O)$ 分部积分，再对右端噪声作高斯分部积分，得到
$$
       \mathbb E[(S_r-\widehat J_f)\varphi(O)]
                 =\sum_e r_e\mathbb E[C_e\cdot\nabla_e\varphi(O)] .
$$
两端都取零时同理。先在 $r=\mathbf1$ 作全套观测 $O^1$，再用新的独立标准高斯 $N'$ 形成 $O_c=r_c O_c^1+\sqrt{1-r_c^2}\,N'_c$。在右侧把 $C_e$ 换成 $\widehat C_e^1$，再对新增噪声分部积分。由条件期望的刻画，
$$
       S_r-\widehat J_f=
         \mathbb E\!\left[
           \sum_{e:f_i\ne f_j}\frac{r_e}{\sqrt{1-r_e^2}}\,
                  \widehat C_e^1\cdot N'_e\ \middle|\ O\right].
$$
给定 $O^1$，这些内积相互独立且均值零，故由 (1) 的逐边等式和条件 Jensen 得 (2)。这个证明没有把不同观测下的两个条件期望当作同一函数。

## 与两份不同信噪比的对应

在所有 $r_c>0$ 时，取[高斯插值](asymmetric.md)中两组系数逐坐标等于 $r_c,r_c^{-1}$。记单份配分为 $F_r,F_{1/r}$，公共变量为 $G$。给定 $g,h$ 后，$G$ 的均值是 $r B(g)+r^{-1} B(h)$。与上面相同，取
$$
      O_e=h_i G_e\bar h_j-r_e^{-1}\sqrt{J_e},\qquad
      O_x=G_x\bar h_x-r_x^{-1}\sqrt{H_x}.
$$
仍有 $s=g\bar h$ 与 $h$ 独立，$O=r B(s)+N$，且
$$
             (D\log F_r)(G)=S_r(O),\qquad
             \mathbb E[J_f\mid G,h]=\widehat J_f(O).                 \tag{3}
$$
第二式由给定 $G$ 后 $g,h$ 独立及上述变量变换得到。第一式中在 $R$ 的场标签作左乘角导数，单份未平均读数为 $\sum_R r_x\sqrt{H_x}\,G_x\cdot a g_x$。右乘 $\bar h_x$，拆出 $P$，再由 $A_x\cdot B_x(s)=0$ 得到所述噪声项。取条件期望即得等式。由 (2) 再投影到 $G$ 即有
$$
 \mathbb E\big[(D\log F_r-\mathbb E[J_f\mid G])^2\big]\le
      \sum_{e:f_i\ne f_j}
       \frac{r_e^2}{1-r_e^2}\,J_e(f_i-f_j)^2
                         \langle T_iT_j-Y_iY_j\rangle .
$$
因而这个逐参数界也控制了[不同信噪比 (4)](asymmetric.md#角流与未消去的项)中保留物理流以后的误差。

另有对任意严格正增益的简短表示。取独立的 $s,N$，设
$$
              O_c=r_c B_c(s)+N_c,\qquad
              O'_c=r_c^{-1} B_c(\bar s)+N'_c ,
$$
其中 $N'_e=s_i N_e\bar s_j$，$N'_x=N_x\bar s_x$，乘法均在四元数上。则
$$
                       \mathbb E[S_r(O)S_{1/r}(O')]=\Gamma .          \tag{4}
$$
事实上对同一组 $G$，交换 $g,h$ 后重复 (3)，所得真实自旋是 $\bar s$，所得噪声正是 $N'$。再用[角分数配对](asymmetric.md#高斯插值)即可。两组噪声边缘各为标准高斯，不能在此处改成独立副本。

## 把一组相对量看全

将图的内边及所有场边分成 $\mathcal A,\mathcal B$ 两类。场边是从固定自旋 $1$ 到场点的边。只计正强边。令
$$
       \mathcal X=\sigma(B_c(s): c\in\mathcal A),\qquad
       \mathcal Y=\sigma(B_c(\bar s): c\in\mathcal B).
$$
若 $f,k$ 都在左端取零、右端取一，$f$ 的变化边只在 $\mathcal B$，$k$ 的变化边只在 $\mathcal A$，写 $\check J_k=J_k(\bar s)$。则
$$
 \boxed{\quad
    \Gamma=\mathbb E\!\left[\mathbb E(J_f\mid\mathcal X)
                             \,\mathbb E(\check J_k\mid\mathcal Y)\right].
 \quad}                                                              \tag{5}
$$

一条证明是令 (4) 中的 $r$ 在 $\mathcal A$ 为 $R_0$，在 $\mathcal B$ 为 $1/R_0$，再送 $R_0\to\infty$。这需要注意 (2) 原来要求其它坐标的增益也至多为一。这里在 $f$ 的变化边上仍有 $O(R_0^{-2})$ 的均方误差，只需在平滑试验时对其余坐标原样保留，误差界中把 $\langle T_iT_j-Y_iY_j\rangle$ 换成一。这是因为 $\mathbb E|\widehat C_e|^2\le\mathbb E|C_e|^2$ 总成立。对 $k$ 同理。固定有限图时，$\widehat J_f(O)$ 在平方均值下趋于 $\mathbb E(J_f\mid\mathcal X)$。确实，弱观测组可先以纯噪声替掉，联合律改变量在总变差下趋零，因为信号有界且维数固定。对有界被预测量，这使条件期望的平方均值误差趋零，直接用总变差对偶比较两个条件期望在任意有界测试上的积分即可。剩余组是完整信号加趋零噪声。给定完整信号后它与目标条件独立，用连续有界函数在信号律下平方逼近目标的真实条件均值，再以这些函数作用于带噪信号即可。另一份照此处理。两份使用同一 $s$，故乘积可取极限。

还有一个不经过极限的证明。对 $\mathcal A$ 子图的每个连通分量可同时左乘一个单位四元数，含固定点的分量不动。这个紧群作用的轨道正是 $\mathcal X$ 的纤维。类似地，$\mathcal Y$ 是按 $\mathcal B$ 连通分量同时右乘的轨道记录。两种作用对易。指数可写成 $U_{\mathcal A}+U_{\mathcal B}$，前项只读 $\mathcal X$，后项只读 $\mathcal Y$。故给定 $\mathcal X$，只需在左乘轨道上用 $e^{U_{\mathcal B}}$ 加权 Haar 平均。若被积函数只读 $\mathcal Y$，这个平均对右乘也不变。两种条件期望因而是对易的正交投影。

$J_f$ 只读 $\mathcal Y$，$\check J_k$ 只读 $\mathcal X$。因此 (5) 右侧就是 $\mathbb E J_f\check J_k$，两份条件均值都只读两种记录的公共信息。在物理律上作左乘分部积分，因 $f$ 在 $k$ 每条变化边两端相等，$\check J_k$ 的导数为零，故该内积为 $\mathbb E P\check J_k$。改在 $\bar s$ 上作 $k$ 左乘，$P$ 的导数为 $\sum R_i T_i$，密度对数导数为 $-P-\check J_k$。故内积等于
$$
              \sum_i R_i m_i-\langle P^2\rangle=\Gamma ,
$$
即得 (5)。例如可把所有奇数、偶数中间截面的竖边分别放在两类中，每类都能支持一个过渡。这个等式只在完整观测时使用条件投影对易，带噪时用的是 (2)–(4)。

## 在较弱观测下的共同预测

若 $0\le r_c\le1$，包括部分或全部场标签完全不观测的情形，取 (2) 证明中的同一耦合，则
$$
         S_r(O)=\mathbb E[S_{\mathbf1}(O^1)\mid O],
         \qquad \mathbb E S_r^2\le\Gamma.                              \tag{6}
$$
事实上给定真实自旋及弱观测后，强观测噪声的条件均值恰为对应增益乘弱观测噪声。先给定强观测时，新噪声与其余量独立。两次使用塔式法则，得到等式。上界由 (4) 在单位增益下的同一角分数平方范数得到，也可直接用[端角二次项](sharpness/quaternion.md#端角与高斯散度)。

特别地，只观测内边的相对量时，
$$
       -\widehat{R\cdot Y}=\widehat{L\cdot Y}=S_r,\qquad
       \|\widehat{J_f}\|_2\le
                 \sqrt\Gamma+\frac{\lambda}{\sqrt{1-\lambda^2}}\sqrt{Q_f},
       \quad \lambda=\max_{f_i\ne f_j}r_{ij}<1.                       \tag{7}
$$
第一式用内边信号在全局左乘下不变，第二式由 (2)、(6) 得到。若 $f$ 只在未观测的边变化，(7) 中的 $\widehat{J_f}$ 等于 $S_r$。

第一式还能给一个有限图下界。任取 $k$ 也连接左右端，且只在 $r_e>0$ 的边变化。把 $\check J_k$ 的每个 $\bar s_i s_j$ 换为 $O_e/(r_e\sqrt{J_e})$，得到观测函数 $V$，因为 $\check J_k$ 对这些四元数实线性。则
$$
     \mathbb E(S_r V)=\mathbb E(P\check J_k)=\Gamma,\qquad
     \mathbb E V^2\le\sum_{e:k_i\ne k_j}
                      J_e(k_i-k_j)^2(1+r_e^{-2}).
$$
噪声贡献由独立性给出。无噪声部分用 $\bar s$ 上的局部转角分部积分两次，得
$$
 \mathbb E\check J_k^2=
    \sum_e J_e(k_i-k_j)^2\langle s_i\cdot s_j\rangle-\Gamma
           \le {\cal D}_k .
$$
因此 (6) 的左侧平方均值至少为 $\Gamma^2$ 除以上述噪声在内的代价。对中间截面交替选取的一半竖边，用任意固定增益 $\lambda\in(0,1)$，其它读数全部放弃，可以只在所选截面改变 $k$，只在另一半改变 $f$，做到两份代价都为 $O_\lambda(A/n)$。这时
$$
           c_\lambda (n/A)\Gamma^2
               \le \mathbb E(\widehat J_f)^2\le\Gamma .
$$
在 $\Gamma\asymp A/(n\log n)$ 时，两端仍相差一个对数因子。这里的上界允许单份物理流有大于 $\Gamma$ 的方差，未预测的部分不会出现在 (6) 中。
