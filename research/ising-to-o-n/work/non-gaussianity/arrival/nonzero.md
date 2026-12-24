# 四次 Laplace 的两个系数不能同时消失

**研究推导，待复核。** 在[相对四阶尺度平均](tangent.md#假设与结论)的条件和记号下，取[三个位置的导数](shadow.md#三枚带星的点对与第三枚星)所用的 $\mathcal W$。

## 结论

有
$$
              \boxed{\qquad \mathcal U=\mathcal W,\qquad u+v>0 .\qquad} \tag{1}
$$
即只要相对四阶亏损在一批长段上累计达到磁振幅对数下降的正比例，就必须出现一项非零的两对重合核。这个结论不预设两种颜色系数中的哪一种出现。

## 三次微分

记 $T=\Delta_1\Delta_2\Delta_3(\mathcal U-\mathcal W)$。由[三星互协方差的消去 (9)](shadow.md#不能有高阶球谐)，
$$
           \operatorname{supp}T\subset\{x_1=x_2=x_3\}.              \tag{2}
$$
所有颜色及编号置换同样成立。并且 $\Delta_4 T=0$。

## 先扣掉已知的三点项

对四点累积量取[两对变量的正性](../summable/average.md#两对变量的正性)中的 $\mathcal S$，即用两个相异实色 $X,Y$ 写
$$
     \mathcal S(f,g;h,k)=-\tfrac12\big[\mathcal U(X_f,Y_g,X_h,Y_k)
                                   +\mathcal U(X_f,Y_g,X_k,Y_h)\big] .\tag{3}
$$
此处右端表示按颜色和窗代入。由四点颜色收缩及各交叉配对可知 $\mathcal S$ 在两对内分别对称，$f=g$ 时右侧两项相同。反过来，三种两对分法的 $\mathcal S$ 线性恢复全部 $\mathcal U$。

记 $\mathcal S_W$ 为 $\mathcal W$ 的相同组合。对 $f$ 实光滑紧支，$K(y,z)=\mathcal S(\Delta f,\Delta f;y,z)$ 为非负分布。记 $K_W$ 为 $\mathcal S_W$ 的相同测试。对 $y$ 给任一固定光滑紧支窗，$K_W$ 在 $z$ 的大球外有界。事实上两枚 $\Delta f$ 的势就是 $-f$。它们分处两个乘积时各个乘积都在固定紧集；它们在同一个乘积时，将 $B=\tfrac12\Delta|x|^{-2}$ 卷到 $f^2$ 上得一个有界且在无穷远为 $O(|x|^{-4})$ 的函数。再乘固定窗的势并卷积 $P$ 仍有界。

由 (2)，$K-K_W$ 对 $z$ 的 Laplace 只支在 $z\in\operatorname{supp}f$。故沿[三星与第四点](../summable/star.md#三次微分不再依赖第四点)的证明，对 $y$ 作非负测试以后 $K-K_W$ 是大球外有下界的调和函数，因而在更远处有界。线性组合给任意测试同一结论。因此 $K$ 在 $z$ 的大球外也有界。$\Delta_y(K-K_W)$ 在全空间对 $z$ 调和，故对 $z$ 恒定。极化后即知每份 $T$ 都与第四点无关。

由 (2)、次数、两对对称及立方群不变，按[三点核 (5)–(6)](../summable/star.md#只剩两种三点核)，存在常数 $\lambda,\mu$ 使得
$$
     \mathcal S_*=\sum_{i=1}^4
        [\lambda P_{ii'}(P_{ik}+P_{il})+\mu P_{ik}P_{il}],
         \qquad P_{ij}=\frac1{4\pi|x_i-x_j|},
$$
与 $\mathcal S-\mathcal S_W$ 有相同的所有三次 Laplace。$i'$ 是同伴，$k,l$ 为另两点。按相同颜色线性关系恢复 $\mathcal U_*$，记 $\mathcal V=\mathcal U-\mathcal W-\mathcal U_*$。于是 $\mathcal V$ 在任意三个位置分别作一次 Laplace 后为零。另有 $\Delta_i\Delta_j\mathcal U_*$ 只支在 $x_i=x_j$ 上。这可直接对每个两条边共一中心的乘积作分布微分，微分任一叶点先使该点与中心重合。

## 剩余的两点形式

对每个固定颜色表，$\mathcal V$ 可以写成六组的和。对应无序对 $i,j$ 的一组形如
$$
   \sum_{a,b} (x_k-z)^a(x_l-z)^b K_{a,b}(x_i-x_j),
                \qquad z=(x_i+x_j)/2 ,                           \tag{4}
$$
其中 $k,l$ 是另两个编号，$a,b$ 是多重指标。$K_{a,b}$ 为三维齐次温和分布，次数 $-2-|a|-|b|$。各和有限。

确实先在共同平移的商空间取 Fourier 变换。动量满足 $p_1+\cdots+p_4=0$。由于任意三枚 $|p_i|^2$ 的积都湮灭这个分布，除原点外，支撑只能在互不相交的六个平面 $p_i=-p_j\ne0, p_k=p_l=0$。在 $i,j$ 对应的平面附近取共轭于 (4) 三组变量的线性坐标。按[子空间上分布的展开](../summable/star.md#同时微分四个位置)，以 $p_k,p_l$ 的点质量导数展开。逆变换这两组点质量给 (4) 的两个多项式。每一系数在剩余动量上齐次，次数 $-1+|a|+|b|$，由九维 Fourier 后的总次数 $-7$ 减去点质量导数的次数得到。这个次数严格大于 $-3$，故有唯一同次数的齐次延拓。具体可以在单位环带上用分布的有限阶界，经二进缩放后在原点附近按 $2^{-j(2+|a|+|b|)}$ 求和，延拓仍齐次。全部减去以后只剩九维动量原点支撑，次数 $-7$ 不容许这种项。因此 (4) 成立，且各平面的表示唯一。

## 带号正性排除多项式增长

记 $h$ 为全部 (4) 中 $|a|,|b|$ 的最大值。假设 $h>0$。先取四枚窗中三枚固定，第四枚取 $k_R=R^{-3}k(\cdot/R)$，$k$ 为光滑紧支环带窗。则
$$
                 |\mathcal S(f,g;p,k_R)|=O(R^h).
$$
对 (4) 中第四点在多项式部分的项直接可见。若它在 $K_{a,b}$ 中，则按第四点的缩放，积分后的上界为 $O(R^{-2})$。确实两个多项式共至多给 $R^{|a|+|b|}$，把该幂提出后，第四点的定标测试及其各阶导数在固定环带一致有界，另外三处保持在固定紧集。$\mathcal S_*$ 直接有界。$\mathcal S_W$ 也有界，因为 $|P*k_R|\lesssim(R+|x|)^{-1}$，与一份固定光滑窗的势相乘后二阶范数有界，梯度放在另一组。

令 $f,g,p$ 为任意实光滑紧支窗，取非负光滑紧支 $p_0\ge|\Delta p|$。对 $k\ge0$，用固定的非负两腿下的半正定性，并把 $\Delta p$ 拆成由 $p_0$ 支配的两份，得
$$
    |\mathcal S(\Delta f,g;\Delta p,k_R)|^2
        \lesssim \mathcal S(\Delta f,\Delta f;p_0,k_R)
                                   \mathcal S(g,g;p_0,k_R)
        =O(R^h).                                                    \tag{5}
$$
第一因子按前述球外有界性是 $O(1)$。两枚星在第一对时，用极化直接得 $O(1)$。所以任意颜色下有两处 Laplace、第四枚取 $k_R$ 时，整个读数至多 $O(R^{h/2})$。对有号 $k$ 也成立。

从 (4) 中选含 $h$ 次幂的一组，把最高次的普通变量放在第四点，对核的两个位置分别加 Laplace。其 $R^h$ 项只能来自这一组。确实第四点若在其它组的核里，该核在第四点取尺度 $R$ 后的上述界不受另三窗上分部影响。若第四点仍在其它组的多项式里，则另一个多项式位置至少中了一个 Laplace。这一点的多项式是调和的，因为对应那一组在三个位置的 Laplace 后为零，在非零动量附近可除掉两个核位置的 Laplace 乘子。等价地，直接在非零的双动量平面附近看 (5) 的分布结论也可。由 (5)，对该组取第四点最高次系数后再在核的两位置作 Laplace 得零。取 $k$ 的有限个矩可分别读出每个最高次单项式，因环带上这些多项式线性无关。两枚 Laplace 在非零的双动量平面上皆可逆，故原来的最高次项为零，矛盾。因此 $h=0$。

## 零阶核的符号

由 O$(N)$ 收缩及置换对称，(4) 现在只需两个偶分布 $A,B$，次数均为 $-2$。例如无序对 $1,2$ 的项是
$$
       A(x_1-x_2)\delta_{\alpha\beta}\delta_{\gamma\delta}
       +B(x_1-x_2)(\delta_{\alpha\gamma}\delta_{\beta\delta}
                         +\delta_{\alpha\delta}\delta_{\beta\gamma}) .
$$
于是 $\mathcal S-\mathcal S_W-\mathcal S_*$ 在 $(f,f;c,d)$ 上的值为
$$
        -B(f,f)-I^2 B(c,d)
                     -I\big((A+B)(f,c)+(A+B)(f,d)\big),           \tag{6}
$$
这里 $c,d$ 表质量一的非负测试，$I=\int f$，$A(f,c)$ 表按相应平移不变核积分，余者同理。

取 $f=f_0\pm\epsilon\,\epsilon^{-3}f_1(\cdot/\epsilon)$，$\int f_0=1$，$c=\epsilon^{-3}c_1(\cdot/\epsilon)$，$d$ 为固定窗。各母窗光滑紧支，$c_1$ 非负且质量一，$f_1$ 任意。$f_0,d$ 支在远离原点的固定小盒内。由次数，(6) 中唯一可能的 $\epsilon^{-1}$ 项为
$$
                     \mp\epsilon^{-1}(A+B)(f_1,c_1).
$$
确实两枚小 $f$ 之间的核读数乘了 $\epsilon^2$ 而有界，含至少一枚固定窗的卷积是光滑函数。树项 $\mathcal S_*$ 也有界，因为两枚小 $f$ 与 $c$ 至多形成两个小距离因子，只含一枚小 $f$ 与 $c$ 则至多形成一个。所有树的局部乘积都可积。$\mathcal S_W$ 仍有界。含 $P*c$ 的一份乘积用二阶范数，因 $P*c=O((\epsilon+|x|)^{-1})$ 且其伙伴的势为 $O((1+|x|)^{-1})$。另一份用梯度二阶范数，因 $P*f$ 的附加项是 $(P*f_1)(x/\epsilon)$，其梯度二阶范数为 $O(\sqrt\epsilon)$。由两种符号的非负性得 $A+B=0$。

再看 $\mathcal U$ 中第一、第二位置各一枚星，第一和第三在一侧，第二和第四镜对。对中心化的星与普通窗乘积，反射内积在所取平均下半正定，**此处要扣掉同侧收缩，跨侧的两种纯二点项还可能与四阶同阶**。下面给出不依赖这些项的提取办法。

固定严格同侧的星窗，普通窗取同侧一个远离镜面的光滑概率窗，宽度和离面距离都在 $R$ 的量级，镜侧作相同选择。先固定 $R$，再取[所选子区间 (3)](tangent.md#可以略去的尺度)的平均。两种纯二点项的平均模均至多 $C/R$，常数与 $R$ 无关。确实星窗的反射平方为 $O(\sigma_i)$，普通窗的反射平方上控为 $C/R$，后者只需相隔 $R t$ 的轴值上界及 $M_{i+l}\le M_i$ 于 $l\ge0$。两项分别用反射 Cauchy 即可。随后令 $R\to\infty$，四阶累积量中的树项已由两枚星分离而消失。$\mathcal W$ 中两枚星的势有分离的紧支撑，普通窗在此处的势及梯度均为 $O(1/R)$，故这部分趋零。(4) 只有 $x_1-x_2$ 一项还在，两枚普通腿各给质量一。因此得到分离反射半正定的矩阵核
$$
     \Delta^2 A(x_1-x_2)\delta_{\alpha\beta}\delta_{\gamma\delta}
         +\Delta^2 B(x_1-x_2)
              (\delta_{\alpha\gamma}\delta_{\beta\delta}
                    +\delta_{\alpha\delta}\delta_{\beta\gamma}),
$$
行指标是 $\alpha,\gamma$，列指标是 $\beta,\delta$。分别取非零反对称表和单位阵作颜色测试，得 $\Delta^2(A-B)$ 与 $\Delta^2(A+(N+1)B)$ 都反射半正定。因 $B=-A$，这迫使 $\Delta^2 A$ 在穿孔空间为零。其次数 $-6$，若只支在三维原点，则只能是一项三阶点质量导数，与偶性矛盾。故 $\Delta^2 A=0$ 全空间成立，温和性和负次数给 $A=B=0$。

## 最后两种树项

现在 $\mathcal S=\mathcal S_*+\mathcal S_W$。在[两系数的测试式 (7)](../summable/star.md#带号测试迫使两系数消失)中，将 $c,d$ 两点均取原点附近半径 $\epsilon$ 的同一光滑单位小窗 $q_\epsilon$。先取 $f$ 固定、支撑避开原点，令 $V=P*f$。树中唯一的 $\epsilon^{-1}$ 项是 $4\lambda I V(0) P(q_\epsilon,q_\epsilon)$，其中 $P(q_\epsilon,q_\epsilon)$ 正比于 $\epsilon^{-1}$。$\mathcal S_W$ 至多是 $O(\epsilon^{-1/2})$。事实上对含有两份 $P*q_\epsilon$ 的乘积取二阶范数，它是 $O(\epsilon^{-1/2})$。若两份各含一个，则一份用有界的二阶范数，另一份的梯度二阶范数是 $O(\epsilon^{-1/2})$，由缩放即得。因此取 $I V(0)$ 的两种符号迫使 $\lambda=0$。

再取 $I=1$ 且 $V$ 在原点邻域内为零。可令 $f$ 为径向有号光滑环带窗。令 $\epsilon\downarrow0$，则 $\mathcal S_*$ 趋于 $2\mu\int f P^2$。在 $\mathcal S_W$ 中，$V(P*q_\epsilon)$ 对小的 $\epsilon$ 等于 $VP$，这里及以下取径向的 $q_\epsilon$。另外 $|P*q_\epsilon|^2-P^2$ 的一次范数为 $O(\epsilon)$，因两者在小球外相等。由 $\widehat B=-\pi^2|p|$ 及 $\widehat{P^2}=\mathrm{const}/|p|$，得到 $\langle V^2,B*|P*q_\epsilon|^2\rangle\to\mathrm{const}\cdot V(0)^2=0$。确实 $\widehat{V^2}$ 和 $|p|\widehat{V^2}$ 都可积，近零用 $V^2-P^2$ 紧支且可积，在大动量上用 $V^2$ 任意至少二阶的导数绝对可积。最后只需上界
$$
       \limsup_{\epsilon\downarrow0}|\mathcal S_W(f,f;q_\epsilon,q_\epsilon)|
                            \lesssim \|VP\|_{\dot H^{1/2}}^2 .
$$
这里右侧是 Fourier 二阶积分带乘子 $|p|$。

取径向光滑环带窗 $f_0$ 满足 $\int f_0=1$、$(P*f_0)(0)=0$，用两个不同半径即可实现。再取 $f_1=-\Delta u$，$u$ 为径向光滑紧支环带窗。则 $\int f_1=0$，$P*f_1=u$，可令 $\int f_1 P^2=\pm1$，因为 $\Delta P^2$ 在穿孔空间不为零。令
$$
             f=R^{-3} f_0(\cdot/R)+r^2 r^{-3}f_1(\cdot/r),
                      \qquad R\to\infty,\quad r\downarrow0 .
$$
先固定 $r,R$ 再取前述 $\epsilon$ 极限。两份势都在原点附近为零，总积分 $I=1$，且 $\int f P^2=\pm1+O(R^{-2})$。按三维 $\dot H^{1/2}$ 的缩放，$\|VP\|_{\dot H^{1/2}}\lesssim R^{-1}+r$。因此两种符号的正性又给 $\mu=0$。这证明 $\mathcal U=\mathcal W$，再由 $\phi$ 上的归一化得到 $u+v>0$。
