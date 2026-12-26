# 真二荷尺度下的非齐次二阶差

**研究推导，待复核。** 要估计整张表上的一个局部读数，可以按**两次微分所触到的位置对**计费。保留同一端两根的实际间距很重要。它让平移差的代价与该端团簇的直径分别入账。下文只对三维最近邻零场自由 XY 在 $\beta_\chi$ 假设[非零磁场全格距极限 W](../normalization.md)，不用柱曲率、正边界磁化或单盒恢复。

## 任意矩阵的比较

先取有限零场铁磁 XY 图，$z_i=X_i+\mathrm iY_i$。写
$$
       C(i+j-k-l)=E[z_i z_j\bar z_k\bar z_l].
$$
这里加减号指带重数的荷表。$H,F$ 是实自旋坐标立方体上的实二次连续可微函数，均为整体反号偶。两张非负对称表 $B,W$ 逐项上盖所有颜色的二阶导数绝对值，即
$$
 |\partial_{ia}\partial_{jb}H|\le B_{ij},\qquad
 |\partial_{ia}\partial_{jb}F|\le W_{ij}.
$$
则
$$
 \boxed{\quad
 |\operatorname{Cov}(H,F)|
       \le \tfrac14\sum_{i,j,k,l}B_{ij}W_{kl} C(i+j-k-l).
 \quad}                                                            \tag{1}
$$
若其中一端对两种内部坐标反射分别为偶，则 $1/4$ 可改为 $1/8$。$B,W$ 不要求半正定，也不要求是同一个权的乘积。

沿用[二阶导数比较](../concentration/hessian.md)里的振幅和双色 FK 图 $\mathcal C$。把该文的 $D_t$ 换成
$$
 D_B=\sum_{ij} B_{ij}(X_iX_j-Y_iY_j).
$$
给定 $\mathcal C$，记任一色簇 $C$ 在其对应坐标 $a$ 的振幅为 $r_i^a$。对簇对 $C,D$，置
$$
 b_{CD}=\sum_{i\in C,j\in D} B_{ij} r_i^a r_j^b.
$$
一色两簇合并时，条件均值 $\bar H$ 的改变量绝对值至多为 $b_{CD}$，因为混合中心差只需沿两簇振幅伸缩。同色簇在增、减两个方向上，$\overline{D_B}/2$ 的变化量绝对值恰为 $b_{CD}$。改变单点振幅 $r_i^a$ 时，条件均值导数绝对值至多为 $\sum_{j\in C} B_{ij}r_j^a$，在 $\overline{D_B}/2$ 中也恰好取到。因此 $\overline{D_B}/2\pm\bar H$ 随第一色振幅及第一色开边增加、第二色开边减少而递增。用条件表的正关联。

独立簇符号部分，两次中心差的平方均值至多为 $b_{CD}^2$。按同文的 Parseval 估计，同色项被 $\operatorname{Cov}(D_B,D_W\mid\mathcal C)/4$ 控制，异色项在取平均后至多为
$$
    E\Big(\sum B_{ij}X_iY_j\Big)\Big(\sum W_{kl}X_kY_l\Big)
       =\tfrac14 E[D_BD_W].
$$
最后一式用表的对称性及共同转角 $\pi/4$。若有分别反射偶的一端，非空公共系数必含一对同色簇，可删去异色项。由 $E[D_BD_W]=\frac12\sum B_{ij}W_{kl} C(i+j-k-l)$ 得 (1)。证明只使用沿振幅变化的一阶差和两簇的混合二阶差，故可用光滑逼近或直接用相同的中心差上界。

## 两条外腿的行和

以下取全格。写 $G(i,j)=E[z_i\bar z_j]$，$a_n=G(0,ne_1)$，$b_n=\sqrt{C(2ne_1-2\cdot0)}$，$d_n=b_n/a_n$。由 W 下的[二荷指数](../pole/exponent.md)、[严格上界](../endpoint/coincidence.md)和[真二荷正规变化](../pole/harmonic.md)，三者的指数分别为 $-q,-D_2,-\alpha$，其中
$$
                  1<q=2\Delta<D_2=q+\alpha<3/2.
$$
取 $R\ge1$。令 $\mu,\nu$ 为非负格点权，各自的总质量至多一，且对任意位置、任意 $1\le u\le R$ 满足
$$
                    \mu(Q_u),\ \nu(Q_u)\le C_0 (u/R)^k,\qquad k>D_2 .
$$
立方体用最大范数。权的支撑不必在同一个盒内。令 $l=1\vee|i-j|_\infty\le R$。则
$$
 \boxed{\quad
       \sum_{x,y}\mu_x\nu_y C(x+y-i-j)
                    \lesssim a_R^2 d_R/d_l .\quad}                  \tag{2}
$$
对外腿一枚用 $Q_{CR}$ 的均匀体窗、一枚用任意坐标薄片，$k=2$ 即够。在体窗单位 $R^{-3}$ 下一枚厚度 $h\ge1$ 的薄片另付 $O(h/R)$。

证明用[原格两尺度比较 (3)](../pole/history.md#结论)。可选正数 $p>q,\ c>\alpha$ 使 $p+c<k$。写
$$
       w_i(x)=1\vee {R\over 1\vee|x-i|_\infty}.
$$
位置比较与正规变化给 $G(i,x)\lesssim a_R w_i(x)^p$。若 $\min(|x-i|_\infty,|y-i|_\infty)\ge10l$，记这个最小值为 $m$，由该比较得到
$$
 C(x+y-i-j)
    \lesssim a_R^2 w_i(x)^p w_j(y)^p
                   (d_R/d_l)(w_i(x)^c+w_j(y)^c).
$$
这里 $m\ge R$ 时只用 $d_m\lesssim d_R$。若 $m<10l$，有 $d_R/d_l\gtrsim(l/R)^c$，用普通复 Wick 配对，右边再加 $i,j$ 互换的一项便足够。对各权按到指定位置的二进距离求和，$w_i^{p+c}$ 的积分一致有界。得 (2)。取 $l$ 在 $[R,CR]$ 时同理用 Wick 和固定倍率比较。

若 $i,j$ 在半径 $r$ 的一盒，$x,y$ 在半径 $s$ 的另一盒，两盒相距 $L\ge 32\max(r,s)$，同一原格比较直接给
$$
      C(x+y-i-j)\lesssim a_L^2
       \frac{d_L}{d_{1\vee|i-j|_\infty}}\,
       \frac{d_L}{d_{1\vee|x-y|_\infty}}.                             \tag{3}
$$
因此近端的两次微分即使由很大一块表产生，仍可保留每一对的尺度。

## 普通偶读数和刚性平移差

设 $H$ 支在 $Q_r$，记
$$
       \mathcal N(H)=\sum_{i,j} B_{ij}/d_{1\vee|i-j|_\infty}.
$$
对 $L\ge32r$ 的任一坐标半空间及其中的任意平方可积函数 $J$，有
$$
 \boxed{\qquad
   |\operatorname{Cov}(H,J)|\lesssim b_L\mathcal N(H)\|J\|_2 .
 \qquad}                                                           \tag{4}
$$
这由 (1)、(3) 对 $H-EH$ 的反射平方及反射 Cauchy 得到。半空间距中心至少 $L$，先对有界柱函数作反射，最后取平方均值极限。若另一端 $F$ 支持在距中心 $L$ 的小盒内且半径至多 $L/32$，(1)、(3) 给 $C b_L^2\mathcal N(H)\mathcal N(F)$。共同平移任一小盒 $\le L/16$ 后作差，可在这两项中再乘平移量除以 $L$。切向平移用[谱锥](../mirror/window.md#位移与代价)留出固定比例空带，法向平移用正时间转移的 $|1-e^{-hE}|e^{-cLE}\lesssim h/L$。

若 $F=\cos \sum_x f_x\cdot s_x$ 可覆盖 $Q_r$，$|f_x|\le A\mu_x/\sqrt{a_R}$，$R\ge32r$，则 (1)、(2) 给
$$
          |\operatorname{Cov}(H,F)|\lesssim A^2 b_R\mathcal N(H).
                                                                    \tag{5}
$$
这也控制探针上出现的一阶变分。例如 $F'=-(\sum g_x\cdot s_x)\sin(\sum f_x\cdot s_x)$ 的 Hessian 还有无界的磁窗因子，不能直接套用 (5)。若仅需探针的平移差，可用下节中实参数插值避开这个因子。

在连续极限中，若在半径 $r$ 的小端用 $C M^3$ 个固定振幅的带噪窗、每窗半径 $r/M$、重叠有界，任意绝对值至多一的偶读数积分掉标准高斯噪声，取[分块导数界](../concentration/hessian.md#分块报告的剂量)便有 $\sum B_{ij}\lesssim M^{6-q}/a_r$。因 $d_r\lesssim d_l$ 于 $l\le2r$，(4)、(5) 分别给
$$
            C M^{6-q}(r/L)^{D_2}\|J\|_2,\qquad
            C A^2 M^{6-q}(r/R)^{D_2}.                               \tag{6}
$$
所有比例先固定再取格距极限。若 Hessian 仅在直径至多 $r/m$ 的位置对上非零，$1\le m\le M$，还可乘 $C m^{-\alpha}$。

## 光滑探针的刚性平移差

设两组大端权 $f,g$ 满足 (5) 的同一上盖，$A$ 有界。设 $|H|\le1$，$U=b_R\mathcal N(H)>0$。对 $|u|\le1$ 有
$$
 \left|\operatorname{Cov}\!\left(H,\cos\sum(f_x+ug_x)\cdot s_x
                                 -\cos\sum f_x\cdot s_x\right)\right|
      \lesssim_A |u|\,U(1+\log^+(1/U)).                              \tag{7}
$$
事实上记第一项的协方差为 $P(u)$。在实区间 $[-2,2]$ 有 $|P|\lesssim_A U$，在复盘 $|u|\le4$ 有 $|P|\lesssim_A1$，由普通二点行和及 Wick 指数矩即可。截 Taylor 多项式到 $n\asymp1+\log^+(1/U)$，使实区间上的函数与一阶导数余项均 $\lesssim_A U$。在 $[-1,1]$ 用多项式 Bernstein 导数界得 (7)。$U=0$ 时由 (5) 即可。

特别地对一枚固定光滑余弦和任意若干个刚性平移差之和，若把平移移到大端后每个窗的差可写成 $ug$，就可分别用 (7)。当 $H$ 关于一张平行镜面对称，而所求的镜面 $M$ 与它相距至多 $r$，$H-MH$ 正是平移差。连续场中对这一类读数取得 (6) 再乘 $O((r/R)(1+\log(R/r)))$，半空间情形由 (4) 后的平移估计免去对数。此处没有把非对称读数视为平移差，也没有把半空间预测换成整个外域的预测。
