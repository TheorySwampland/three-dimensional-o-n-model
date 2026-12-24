# 留一根空轴时切向条件只用静态二点

**研究推导，待复核。** 三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$ 及 $\limsup_R Rg_R>0$。沿用[整格报告](dirichlet.md)的精度长度 $L$、固定倍率 $t$、带宽 $H$、块宽 $\epsilon$、带内切向距离下限 $b$，以 $S=\sqrt2\,s$ 计。只观测其中任一批 $1\le k<N$ 根实轴 $Y$，另留一根不读的轴 $X$。这里用[梯度平方版本](lipschitz.md#回到球面)改写切向费用，不再只看逐点的 Lipschitz 常数。

## 结论

在同一条带内令 $A,T$ 是边长 $\epsilon L$ 的小块，$X_A$ 表块内 $X$ 的算术平均。令
$$
   K^+(A,T)=\frac1{|A||T|}\sum_{i\in A,j\in T}K^+_{ij},\qquad
   G^Y(A,T)=\mathbb E[X_A X_T\mid Y_{\mathbb Z^3}] .
$$
前者为[真实留侧普通桥](dirichlet.md#结论)的总质量平均，后者是给定原图整份 $Y$ 后的真实横轴二点，**两者均不使用噪声报告**。在有限图上，$G^Y$ 可直接从半径由 $Y$ 决定的剩余球面图读取，包括只留一根空轴时的 Ising 图。在全格上用条件期望定义，非负性由有限图对非负柱函数作测试再取极限。

以 $A$ 为中心取切向最大范数距离介于 $dL$ 与 $2dL$ 的格状小块集 $\mathcal T_d$，$d\ge1$ 为二进。按固定带和平铺取块，块数至多 $C_{H,\epsilon}d^2$。写
$$
        F_d(A)=\sum_{T\in\mathcal T_d} L K^+(A,T),
        \qquad
        R_d(A)=\mathbb E\max_{T\in\mathcal T_d} L G^Y(A,T).
$$
下列是[整格每体积高斯熵与单点预测 (4)、(6)](surface.md#只需一条带内的切向尾)对这批 $Y$ 轴成立的充分条件。对每个固定 $H$ 和任意小的固定 $\epsilon$，要求
$$
       \boxed{\quad
         \lim_{b\to\infty}\limsup_{L\to\infty}
                    \sup_A\sum_{d\ge b}\sqrt{F_d(A) R_d(A)}=0 .
              \quad}                                                \tag{1}
$$
距离按小块中心计，取整时块宽可在 $\epsilon L$ 的固定倍数内。可将 (1) 的每项换成 $F_d(A)$ 与该项的较小值。前者用[直接 Lipschitz 估计](dirichlet.md#先截断没有给真镜面的预测)。

例如，若有 $\eta>0$ 和某个 $p>2/\eta$ 使
$$
       F_d(A)\le C d^{1-\eta},\qquad
       \|L G^Y(A,T)\|_p\le C_p/d \quad(T\in\mathcal T_d),
                                                                    \tag{2}
$$
那么 $R_d(A)\le C_p d^{-1+2/p}$，(1) 成立。第一条只要求留侧相对普通质量有任意正幂增益。若只用二点的红外界和条件 Jensen，则 $F_d(A)\le C d$，$R_d(A)\lesssim\log(2d)$。后者将 $X_A^2+X_T^2$ 作条件平均，按固定窗的次高斯界对各块求并即可。这里未证明 (2)。

## 在求协方差以前去掉目标的高通

按[带序](surface.md#只需一条带内的切向尾)读取报告，对当前大块 $B$，此前的报告为 $\mathcal P$，其中同一条带内的支撑记为 $J$。在互信息上界中只把 $B$ 自己换成逐点报告 $O_B(r)$，$0\le r\le t$。照[完整报告的证明](dirichlet.md#先截断没有给真镜面的预测)写
$$
       a_i=\mathbb E[Y_i\mid\mathcal P,O_B(r)],\qquad
       v_i=\mathbb E[Y_i\mid\mathcal S,O_B(r)] ,
$$
其中 $\mathcal S$ 是真负半空间。每个目标小块 $A\subset B$，把 $|A|^{-1}\sum_{i\in A}a_i$ 截到半径 $K/\sqrt L$ 的球，得到 $w_A$。以 $w_i=w_A$ 在整块内取相同的向量。

在 (4) 的[配方](dirichlet.md#先截断没有给真镜面的预测)中仍可用这个 $w_i$。平均后的误差，对所有 $B$ 及小块一起求和，至多是
$$
       \sum_B\sum_{i\in B}\mathbb E|w_i-a_i|^2
                  \le C_{p,t}\big(K^{2-p}+\sqrt\epsilon\big)|D|/L
                          \quad(2<p<3).                             \tag{3}
$$
右边 $D$ 是铺块前的完整大立方体。截断用[原报告逐点矩](local.md#结论)及 Jensen。高通平方和先对每个 $A$ 用条件 Jensen，把 $\mathcal P,O_B(r)$ 换成 $D$ 上精度 $t/L^2$ 的完整报告，再求和用[高通预测 (3)](local.md#从两种精度得到单点高矩)。各个 $B$ 使用不同历史也可如此处理，因为比较的完整报告总是同一分布。于是所需的协方差按 $A$ 收拢，变成
$$
        \mathbb E\operatorname{tr}
                       \operatorname{Cov}(Y_A,w_A\mid\mathcal S,O_B(r)).
                                                                    \tag{4}
$$
单面信息上界仍由[完整报告 (2)](dirichlet.md#完整报告对真镜面的熵)成立，删轴只会减少该互信息。

## 加一次噪声，保留整个梯度的界

将 $\mathcal P$ 改为两倍精度的同窗报告 $\mathcal P^+$。在 $w_A$ 中用 $(\mathcal P^++Z')/\sqrt2$ 代入原始标准噪声坐标，$Z'$ 为独立新标准噪声，然后只对 $Z'$ 平均，所得函数为 $w_A^+(\mathcal P^+,O_B(r))$。它给出相同的 (4)。对每个输入值有
$$
        \sum_{T\subset J}\|\nabla_T w_A^+\|_{\rm HS}^2
                                                 \le K^2/L .        \tag{5}
$$
确实每个报告坐标的导数等于原有界向量与相应 $Z'$ 坐标的内积，这些坐标正交归一。这里 $\nabla_T$ 是对一枚小块的全部实轴标准报告坐标求导。不能将这些梯度各自先取上确界再求和。

固定 $\mathcal S,O_B(r)$，用 $\varphi$ 表对 $\mathcal P^+$ 的噪声也平均以后的 $w_A^+$。此时 $\varphi$ 是 $J$ 内 $Y$ 的光滑函数。对任意位置 $j\in T\subset J$，
$$
     \|\nabla_{S_j}\varphi\|_{\rm HS}^2
         \le\frac{2t}{L^2|T|}
             \mathbb E_{\rm noise}\|\nabla_T w_A^+\|_{\rm HS}^2 .
                                                                    \tag{6}
$$
上式仍可用于球内的削弱自旋。先前各带报告所用的自旋已经包含在 $\mathcal S$ 内，不再求导。

## 在未读轴上收回标记路

给定 $\mathcal S,O_B(r)$，在[标记路梯度平方 (4)–(5)](lipschitz.md#回到球面)中，$K_{ij}(\psi)$ 取当前后验的标记路，按 $S$ 单位同时换算自旋及梯度。两处标记都在正侧。对 (6) 中的非负函数取标记路后积分，有
$$
  \begin{aligned}
        \mathbb E K_{ij}(1)&\le K^+_{ij},\\
        \mathbb E K_{ij}(\|\nabla_{S_j}\varphi\|_{\rm HS}^2)
         &\le\frac{2t}{L^2|T|}
                      \mathbb E[X_i X_j\|\nabla_T w_A^+\|_{\rm HS}^2].
  \end{aligned}                                                       \tag{7}
$$
说明第二式。先在有限周期图固定路径。按真实报告律平均时，当前后验的归一因子消去，剩余物理作用与 $B$ 的报告似然都在削弱半径处积分。此处的报告二次项用
$-r\sum_{i\in B}|Y_i|^2/(2L^2)$，故在削弱自旋 $pS$ 上给出的仍是信号 $pY$ 的正确高斯似然，积分为一。$\mathcal P^+$ 的信号也用 $pY$。此前各带的位置没有削弱，因为路严格留在正侧。在真过去上积分以后，所得为**原图**中限制路径留侧、给定删路半径后取测试的正积分。因此可放开路径的留侧限制，放开后连此前各带的测试也按删路半径取值。

这一步以后，测试只通过 $Y$ 及独立噪声读取自旋。原图上在 $i,j$ 各插入一枚 $X$ 轴，沿 $X$ 端出发，唯一可接的同色端就是另一枚 $X$。于是标记路积分正好等于第二式右端。可先对 $Y$ 多项式用[球面径向展开 (3)](../../continuity/return.md#带标号的球面积分)，全部测试腿都随削弱半径改变；再在闭球乘积上一致逼近。有限报告的噪声卷积使这里需要的测试连续有界。若先前报告中也用了 $X$，就不能作这一步。热力学极限及真面处理可按[同一面逼近](dirichlet.md#先截断没有给真镜面的预测)，给定 $L$ 及报告位置时这里只用有界柱函数的噪声平均。右边还可把 $X_i X_j$ 换成给定整份 $Y$ 的条件均值。

## 切向壳

对 (4) 用梯度平方比较，先固定 $i,j$，再对所给资料和 $i\in A,j\in T$ 用 Cauchy。按 (7)，每个 $T$ 的费用至多
$$
     \frac{C_t\sqrt{|T|}}L
       \sqrt{K^+(A,T)\,
            \mathbb E[G^Y(A,T)\|\nabla_T w_A^+\|_{\rm HS}^2]} .
$$
对同一壳的 $T$ 再用 Cauchy 及 (5)。因 $|T|\asymp_\epsilon L^3$，得到
$$
    L\left|\mathbb E\operatorname{tr}
                 \operatorname{Cov}(Y_A,w_A\mid\mathcal S,O_B(r))\right|
            \le C_{\epsilon,t} K\sum_{d\ge b/2}\sqrt{F_d(A)R_d(A)} .
$$
不同壳可各自改用逐点 Lipschitz 界。用此式及 (3) 代替[原来的一次矩条件](dirichlet.md#先截断没有给真镜面的预测)中相应两项，以同一顺序取极限，证明 (1) 的充分性。
