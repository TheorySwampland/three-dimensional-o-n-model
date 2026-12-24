# 盒缝外净二荷的一枚反端通量

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理)的平移不变态，先取热力学极限。不需 W 或振幅下界。以下把[单桥的通量比较](../reconnect/prefix.md#结论)用于一张有界盒缝的全部记录。主要结果是带一对额外普通腿作权的平方估计。

## 结论

取充分大的二进半径 $r\le s$，令
$$
       D=v_s-v_r,\qquad
       \mathcal E(r,s)=F(r)-F(s)+E_r^2+E_s^2
$$
为[前缀比较](../reconnect/prefix.md#结论)中的普通壳差及通量费用。取原点附近有限盒 $\Lambda$，盒及其全部邻点支于 $|x|\le r/100$。用[实横场割缝](../plateau/seamfield.md#平面副本与实高斯变量)沿全部出盒边分割，取净二荷记录。记 $A(P,Q)$ 为内侧加 $z_P z_Q$ 的积分。记 $B(f_1,\ldots,f_k;g_1,\ldots,g_{k-2})$ 为外侧加 $\prod_i\bar z_{f_i}\prod_j z_{g_j}$ 的积分，$k=2$ 时省略分号。与该文一样，$z=s^1+\mathrm i s^2$。

取内侧任意两个格点概率 $P,Q$，外侧任一非负非零窗 $H$，支于 $|x|\le r/100$。令 $\theta$ 走过距原点 $r/2$ 的六张坐标反射，置
$$
                 K=r\sum_\theta B(H,\theta P,\theta Q;\theta H).
$$
有
$$
 \boxed{\quad
          \int A(P,Q)\,\frac{B(H,D)^2}{K}\,d\omega
                                        \lesssim \mathcal E(r,s).
       \quad}                                                       \tag{1}
$$
$\omega$ 及积分的极限定义见下。若另有
$$
        \|Q\|_\infty\lesssim r^{-3},\qquad
        \|H\|_\infty\lesssim r^{-2},
$$
则 $K$ 在 (1) 中可换为
$$
 \boxed{\qquad
              K_*=r^{-1}B(H,J,J;J),\qquad
       J(x)=r^{-2}\mathbf1_{\{r/2\le|x|\le 2r\}} .
          \qquad}                                                   \tag{2}
$$
此时两种权均满足
$$
                 \int A(P,Q)(K+K_*)\,d\omega\lesssim1 .           \tag{3}
$$
特别，$P$ 仍允许真点。母窗不要求光滑。

## 测度及热力学极限

在有限偶周期图作割缝展开。先把内侧积分 $A$ 用通常的乘积球面测度计算，不乘真空归一。将全图配分的倒数放在外侧 $B$ 中，留给 $\omega$ 的是缝上实高斯乘积概率与副本表系数。这样所有式子的左右齐次性与[原割缝定义](../plateau/seamfield.md#平面副本与实高斯变量)相同。

固定 $r,s$ 后，按记录 $\lambda$ 逐份取极限。确实，$B$ 可写成全图期望，只须在插入式中消掉所有盒内边及出盒边的原作用，再乘外侧缝端的因子及规定的外侧标签。所有这些额外因子有固定的局部支撑。对 $\xi$ 及副本表有统一上界
$$
                    C_{r,s,H}\exp\Big(C_{r}\sum_e|\xi_e|\Big)
$$
且副本表系数本身可和。内侧积分也满足这个界。故各个线性配对与有界筛选均可传到极限。极限 $A,B$ 在非负窗上非负。各净荷配平的非零非负插入在连通侧为正，或者在后面的平方估计用对偶形式并在分母为零处作通常约定。这里的 $\omega$ 始终只看出盒边，盒的镜像不须成为同一份记录的一部分。

## 读出盒缝的局部函数

对任意实有界可测筛选 $h(\lambda)$，先将它在其它净荷上置零。把缝边的原作用换为上述插入 $h$ 的展开，除以原缝作用，得到局部函数 $L_h$。固定盒时绝对有界，由上一段的高斯控制即得。$L_h$ 只依赖盒及其邻点，平面总荷为零。令
$$
             U_h=L_h z_P z_Q\bar z_H .
$$
于是对外侧窗 $g$，
$$
            \langle U_h\bar z_g\rangle
                      =\int h A(P,Q) B(H,g)\,d\omega .              \tag{4}
$$
$U_h$ 有净一荷，均值为零。关于前述六张面之一，含复共轭的反射记为 $\Theta$。在两张互离的盒缝分别展开，条件于所有横向坐标后取平面角 Fourier 系数，各份非负窗插入都给非负权。以
$|h(\lambda)h(\lambda')|\le(h(\lambda)^2+h(\lambda')^2)/2$
并利用反射对称，得
$$
         \langle U_h\,\Theta U_h\rangle
             \le \int h^2 A(P,Q)B(H,\theta P,\theta Q;\theta H)\,d\omega .
                                                                    \tag{5}
$$
去掉一份筛选时即恢复那一侧全部原缝作用。即使筛选原本限于净二荷，也可在去掉时允许所有记录，因为未给该盒增加其它标签。

由[近面向远面](../../continuity/prediction.md#结论)及[球壳通量的比较](../reconnect/prefix.md#端点函数的-laplace)，对任一支在 $|x|\le r/100$ 的有界局部净一荷读数 $U$，有
$$
             |\langle U\bar z_D\rangle|^2
               \lesssim \mathcal E(r,s)\, r
                                   \sum_\theta\langle U\,\Theta U\rangle .
                                                                    \tag{6}
$$
所引证明在端点函数的 Laplace 界、壳与通量的比较和通量矩阵三个步骤，只用支撑、零均值和六个反射平方，不用路径正性。将 (4)–(5) 代入 (6)，再对有界 $h$ 取对偶即得 (1)。具体地取 $B(H,D)/K$ 的有界截断，或先在 $K>0$ 上截断，再以 $K=0$ 上任意筛选验证分子相应为零。

## 镜像的真点可平滑

按[整体平移 (2)](../plateau/spread.md#整体平移)，每张面可取支于 $|x|\le r/30$、高度至多 $Cr^{-3}$ 的概率 $w$，使
$$
       \langle U_h\,\Theta U_h\rangle
           \lesssim\sum_{a,b}w(a)w(b)
                        \langle \tau_a U_h\,\Theta\tau_b U_h\rangle .
$$
这里连同缝边、筛选函数一起平移。与 (5) 一样取两份筛选的平方平均，再把未反射的一份移回原点。由平移不变性得
$$
 \begin{aligned}
      \langle U_h\,\Theta U_h\rangle
       &\lesssim\int h^2 A(P,Q)\sum_{a,b}w(a)w(b)
                     B(H,T_{ab}P,T_{ab}Q;T_{ab}H)\,d\omega,\\
      T_{ab}&=\tau_{-a}\theta\tau_b .
 \end{aligned}
$$
所有 $T_{ab}$ 的镜像窗都支在 $J$ 的支撑内。在 (2) 的假设下，$T_{ab}Q\lesssim J/r,\ T_{ab}H\lesssim J$。固定 $b$ 后，$\sum_a w(a) T_{ab}P\lesssim J/r$，用的是 $P$ 总质量一。每份外侧积分非负，先支配两枚体积窗，再平均真点即可把 $r$ 倍的反射平方控制为 $C\int h^2 A(P,Q)K_*\,d\omega$。代入 (6) 给出 (2)。

最后把 (3) 中积分粘回全图。以 $K_*$ 为例，是
$$
                  r^{-1}\langle z_P z_Q z_J\bar z_H\bar z_J^2\rangle .
$$
以[同号逐次上界](../plateau/planar.md#每条腿的对数费用)及 $V(x,y)\lesssim(1+|x-y|)^{-1}$ 控制，$P,Q$ 与两种外窗的配对至多常数，两枚总质量为 $O(r)$ 的体积窗配对至多 $Cr$，即得所需。$K$ 中 $\theta P,\theta Q$ 与 $P,Q$ 各隔正比例距离，与 $\theta H$ 的配对由后者的体积高度控制，结果相同。

## 与二荷正部的关系

由[逐缝二荷锥](../plateau/seamfield.md#每张缝的二荷锥)，
$$
                       B(D,D)_+\le\frac{B(H,D)^2}{B(H,H)} .
$$
因而对任意 $M>0$，(1) 给出
$$
     \int_{\{K\le M B(H,H)\}} A(P,Q) B(D,D)_+\,d\omega
                                \lesssim M\,\mathcal E(r,s) .
$$
(2) 的条件下亦可用 $K_*$。要去掉筛选，尚须控制额外一对腿相对原净二荷权过大的记录。(3) 单独不足以作这种替换。
