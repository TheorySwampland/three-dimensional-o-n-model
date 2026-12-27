# 从实际余项读出同一份形式漂移

**逐点的条件推导，待复核。** 用[最高阶出现一步误差](socle.md)的真实中心、有限柱坐标 $\varphi$、形式方程 $f(x)$ 和 $D(v)$。本页把[真实祖先四角](remainder.md)接到该有限代数的最高阶，不要求先知道 $m-1$ 阶的实际 Taylor 展开，也不要求在驻定理想之外有低阶 DLR。关键是**将驻定商上的概率和对数分别线性提升**。两种提升的乘积误差与真实余项在同一阶计算。

## 一阶已知时所需的剩余条件

实际字母律记 $Q_i$，趋向固定律 $q$。在访问峰上令
$$
               x_i=Q_i\varphi,\quad r_i=|x_i|,\quad
           v_i=(Q_iK-Q_i)\varphi,\qquad d_i\downarrow0 .
$$
只需 $|v_i|\le C d_i$ 和逐个固定柱 $F$ 上
$$
          (Q_iK-Q_i) F = D(v_i) F+o(d_i).                          \tag{1}
$$
取 $m\ge2$ 固定，$P_m$ 为 $f$ 的 $m$ 阶截断。目标为[慢峰方向所需的 (5)](../relative/direction.md#一条能直接试验的余项)
$$
                 v_i=P_m(x_i)+o(d_i+r_i^m).                        \tag{2}
$$

记 $R=\mathbb R[[x_1,\ldots,x_r]]$，极大理想为 $\mathfrak m$，$I=(f)+\mathfrak m^m$。在 $B=R/I$ 上由[截面 (1)](socle.md#一份固定的形式方程)有一份明确的驻定律 $\bar\nu$。取线性截面 $s$ 将 $B$ 提到次数小于 $m$ 的多项式，保持实常数和每个 $x_j$，正阶只提到无常数项的多项式。这是可行的，因为 $f=O(x^2)$。置
$$
       P_\Lambda(x)=s(\bar\nu_\Lambda/q_\Lambda)(x),\qquad
       T_\Lambda(x)=s\big(\log(\bar\nu_\Lambda/q_\Lambda)\big)(x).
$$
这些是**固定**的多项式，不需要从各条实际序列分别拟合。$P_\Lambda(x)$ 对固定 $x$ 在缩小观察区及跨 $K$ 时都按基准条件期望相容，因为 $s$ 是线性的。$T_\Lambda$ 不必就是 $P_\Lambda$ 取对数再截断。二者的每个系数都有[实矩盒上盖](stationary.md)，$T_\Lambda$ 的每个系数还有指数四角差。

设有实数 $\rho_i\to0$，满足
$$
       \rho_i\ge d_i+r_i^m+|P_m(x_i)|.
$$
对 $j=0,\ldots,\lceil2\log_b(2+|\log\rho_i|)\rceil$，令 $Q_{i,j}$ 为这次访问内向细处追溯 $j$ 步的祖先，$Q_{i,0}=Q_i$。比较全部这些律时用**同一个** $x_i$。对 $\Lambda=B_N$，记 $M_{i,j,\Lambda}=(Q_{i,j,\Lambda}+q_\Lambda)/2$，要求

1. 有 $p>1$、$a<\infty$ 使
   $$
      Z_{i,j,\Lambda}=
        \frac{Q_{i,j,\Lambda}-q_\Lambda P_\Lambda(x_i)}
                                    {\rho_i M_{i,j,\Lambda}},\qquad
          \|Z_{i,j,\Lambda}\|_{p,M_{i,j,\Lambda}}
                          \le C e^{a j}(1+N)^a .                   \tag{3}
   $$
   只需各固定目标盒向细追溯涉及的半宽，即 $N\le C_0(2+|\log\rho_i|)^2$，每个固定 $C_0$ 均可用，常数 $C,a$ 共同。另要求实际和基准有[真实祖先分隔](../armmotion/rectangle.md#假设和结论)。若 $\rho_i=O(d_i+r_i^m+|P_m(x_i)|)$，下条不需。
2. 如果沿一列 $\rho_i/(d_i+r_i^m+|P_m(x_i)|)\to\infty$，则在每个这样的子列再取子列后，至少一只固定盒的 $Z_{i,0,\Lambda}$ 有非零极限。这是只针对增大了的归一量的条件。
3. 下述 (6) 定义的最高阶对数系数的根极限能写为 $\partial H_*$，其中 $H_*$ 有[单个弱矩的三次方层权](../weakform/upgrade.md#三次方权的势和根)。实际所需的根极限及指数逼近由 (3) 推出。若用[补读](ladder.md)，也只需提升它的粗侧传回项。

则 (2) 成立。还可将 $Q_i$ 的误差在每枚固定柱上识别到 (10)。下文也给出 $r_i=0$ 时的同一推导，不用除以 $r_i$。

## 将取值的误差记录在一个新方向

省略 $i$。一切形式式子在 $m$ 次截止下取值。对 $g\in I$，写 $[g]_{\le m}$ 为多项式截断。映射
$$
      \lambda_i(g)=\rho_i^{-1}[g]_{\le m}(x_i)
$$
在 $I/\mathfrak m^{m+1}$ 上有共同上界，且在 $\mathfrak m I$ 上为 $O(r_i)$。事实上取各 $f_j$ 及次数 $m$ 的单项式为生成元。乘以有界次数的单项式后，截断的尾至多 $C r_i^{m+1}$，故由 $\rho_i$ 的定义得到两句。抽取共同极限 $\lambda:I/\mathfrak m I\to\mathbb R$。在实向量空间 $\mathcal A=B\oplus\mathbb R\epsilon$ 上令
$$
 \begin{aligned}
     a\cdot b &= ab\ \text{在 }B\text{ 中的值}
                       +\lambda(s(a)s(b)-s(ab))\epsilon,\\
     a\epsilon &=a(0)\epsilon,\qquad\epsilon^2=0 .
 \end{aligned}                                                       \tag{4}
$$
这是把 $R/\mathfrak m I$ 的核 $I/\mathfrak m I$ 沿 $\lambda$ 推到一维得到的乘法，$\lambda=0$ 时也保留一个独立的平方零方向。结合律也可直接展开，因 $I$ 中的一项乘以 $s(a)$ 后与乘 $a(0)$ 模 $\mathfrak m I$ 相同。于是 $\mathcal A$ 的极大理想杀掉 $E=\mathbb R\epsilon$。有代数同态
$$
                   g\longmapsto\bar g+\lambda(g-s(\bar g))\epsilon
                        \quad\text{从 }R\text{ 到 }\mathcal A .
$$

由 (3) 再取子列使全部固定盒 $Z_{i,0,\Lambda}$ 有极限 $Z_\Lambda$。固定盒上 $M_{i,0,\Lambda}\to q_\Lambda$，故这些 $Z_\Lambda$ 相容，定义零质量泛函 $\zeta_\Lambda=q_\Lambda Z_\Lambda$。令
$$
                         \mu=\bar\nu+\epsilon\zeta                 \tag{5}
$$
按 (4) 的线性分裂读取。$P_\Lambda$ 保持归一和对 $\varphi$ 的真实坐标，故 $\zeta\varphi=0$，$\mu\varphi$ 正好是 $R$ 中 $x$ 在 (4) 下的像。若 $\rho_i^{-1}v_i\to v$，由 (1) 和 $P_\Lambda$ 的通道相容性，
$$
                      \mu K-\mu=\epsilon D(v).
$$
因此只需把最高阶根条件接回[最高阶方程 (2)](socle.md#允许一份未驻定的最高阶)。

## 分开提升概率和对数后的四角估计

定义校正
$$
     B_\Lambda(x)=[\log P_\Lambda(x)]_{\le m}-T_\Lambda(x)
                  \in I,\qquad
     W_{i,j,\Lambda}=Z_{i,j,\Lambda}+\rho_i^{-1}B_\Lambda(x_i).
$$
在 (5) 中的最高阶对数系数恰为
$$
       [\log(\mu_\Lambda/q_\Lambda)]_\epsilon
           =Z_\Lambda+\lambda(B_\Lambda)
           =\lim_i W_{i,0,\Lambda}.                                \tag{6}
$$
事实上 (4) 的同态将 $P_\Lambda$ 送到 $\bar\nu_\Lambda/q_\Lambda$ 且无 $\epsilon$ 项，再取有限对数即得。$B_\Lambda$ 的每个系数是固定有限次乘积之和，有任意有限矩多项式盒界。$\lambda_i$ 在 $I$ 的截止空间上一致有界，故校正项也有同样的矩界。它本身不要求指数四角差。

说明[真实余项证明](remainder.md)中要换的两处。先写 $q$ 真实后验条件平均为 $\mathsf E$，上标 $+$ 表粗盒。定义多项式
$$
          A_\Lambda(x)=[\log\mathsf E e^{T_\Lambda(x)}]_{\le m}
                                    -T_\Lambda^+(x).
$$
它的系数是低阶 $T$ 的条件累积量及粗端 $T^+$ 的线性组合。由[薄片估计 (4)](slice.md#条件累积量仍有四角差)和 (1) 的[驻定盒上界](stationary.md#驻定有限代数的盒对数自动具有指数四角差)，全体系数都有指数四角上盖，且 $A_\Lambda\in I$，后一句由模 $I$ 的精确概率相容性得到。故 $\rho_i^{-1}A_\Lambda(x_i)$ 仍有相同的四角上盖。形式恒等式给
$$
         B_\Lambda^+-\mathsf E B_\Lambda
                = A_\Lambda
                  +\text{属于 }\mathfrak m I\text{ 的项}
                             \pmod{\mathfrak m^{m+1}}.             \tag{7}
$$
确实在 $\log\mathsf E e^{T+B}$ 中，除 $\mathsf E B$ 外每个含 $B$ 的项还至少有一个正阶因子。余项的各系数有任意有限矩的多项式盒界，按 $\lambda_i$ 只付 $O(r_i)$ 乘多项式。由 $r_i\le\rho_i^{1/m}$，可归入[逐层的 (6)](remainder.md#高阶项怎样传到粗表)中趋零的费用。该文用共同平均律更新 $Z$ 的部分原样成立，因为 $P_\Lambda$ 的**线性**传递精确。

在终止层，取好事件如该文 (7)，每个次数 $k<m$ 的 $P_\Lambda$ 系数用 $x_i$ 当前方向的值，$r_i=0$ 时置该项为零。现在
$$
            \rho_i^{-1}\left(\log(Q_{i,j,\Lambda}/q_\Lambda)
                                          -T_\Lambda(x_i)\right)
$$
在好角上与 $W_{i,j,\Lambda}$ 的一阶平均差至多为 $C e^{Cj}(1+N)^C\rho_i^{\eta}$，某个 $\eta>0$。这是将 $\log P_\Lambda$ 保留到 $m$ 次，余下 $\rho_i^{-1}r_i^{m+\eta'}$ 及真实 $Z$ 乘小量，按 $p>1$ 和多项式的任意固定高矩估计。坏角只须对 $W$ 去尾。$T_\Lambda$ 的四角上盖可直接使用。因而该文的几何求和原样给
$$
                    E|\delta_\square [\log(\mu_\Lambda/q_\Lambda)]_\epsilon|
                                   \le CM(1+N)^C e^{-c g}.          \tag{8}
$$

由[混合表与局部根 (2)](ladder.md#混合表和局部根)，最高阶对数比有指数小的柱逼近。此处的代数不必分次，证明中取线性分裂后，$\epsilon$ 只出现一次且单独出现，其余为已知低阶的有限乘积，可用任意固定高矩。故 (1) 的[补读分解](ladder.md#假设和结论)按 $\epsilon$ 系数同样成立。这就解释了第三项假设的精确含义。

## 读出有限阶方程

由 (5) 至 (8) 及第三项假设，用[最高阶结论 (3)](socle.md#允许一份未驻定的最高阶)得
$$
           \lambda(f)=v,\qquad
           \lim_i\frac{P_m(x_i)-v_i}{\rho_i}=0 .                   \tag{9}
$$
若 $\rho_i/(d_i+r_i^m)\to\infty$，则 $v=0$，$\lambda$ 消去 $f$ 及 $\mathfrak m^m$，故 $\lambda=0$。这时 (4) 为分裂代数，(3) 的[输入律修正公式](socle.md#允许一份未驻定的最高阶)给 $\mu=\bar\nu$，故 $Z_\Lambda=0$ 对所有固定盒。而 (9) 还给 $|P_m(x_i)|=o(\rho_i)$，矛盾于第二项假设或所取 $\rho_i$ 的上界。因此 $\rho_i=O(d_i+r_i^m)$，得 (2)。

同一公式还对任意固定柱 $G$ 给
$$
 \boxed{\quad
     Q_iG=[\nu(x)G]_{\le m}(x_i)
              + C(v_i)G-D\big(C(v_i)\varphi\big)G
                                  +o(d_i+r_i^m).
       \quad}                                                       \tag{10}
$$
因为 $\nu(x)G$ 经 (4) 的同态送到 $\nu(\mu\varphi)G$，其 $\epsilon$ 分量正是 $\lambda(\nu(x)G-s(\bar\nu G))$。按 $\rho_i$ 相乘即可。若目标仅是 (2)，不需要 (10) 在随步长增长的盒上也有速率。

这里仍需实际峰满足 (1)、(3) 和第三项的弱势提升；放大归一量时还需第二项。特别没有用固定柱系数逐个收敛代替 (3) 对祖先盒的控制。
