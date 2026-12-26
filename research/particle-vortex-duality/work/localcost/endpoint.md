# 任意有限荷测度的临界磁通方程

**分析引理，研究推导待复核。** 用[平滑源的一致估计](lorentz.md)取三次小源极限。这里的方程只在分布意义下给散度与旋度。无需先从每枚点荷抽取径向模型，也不要求荷在零容量集合上消失。

## 结论

设 $c_*>0$，$\rho$ 为紧支中性实测度，$F$ 为实 Schwartz 一形式。有唯一向量场对满足
$$
    \boxed{\quad
         v_F=3c_* |Z_F|Z_F,\qquad Z_F=F+\nabla u_F,\qquad
         \operatorname{div}v_F=\rho,\qquad
                     v_F\in L^{3/2,\infty}(\mathbb R^3).
          \quad}                                                   \tag{1}
$$
势 $u_F$ 模常数取值，$\nabla u_F\in L^{3,\infty}$。若 $\rho_j$ 支于共同紧集，总变差有界，中性且弱星趋于 $\rho$，$F_j\to F$ 于 Schwartz 空间，则相应的 $v_{F_j}$ 一致有弱三半次界，在每个有界域的 $L^p$ 中强趋于 $v_F$，$1\le p<3/2$，并在强缓增分布中收敛。

若有原 GG 的[小源条件](lorentz.md#结论)，则有以下更具体的逼近。取 $T_j\to\infty$，$\rho_j$ 为上述类别中的光滑密度，取[式 (1)](lorentz.md#结论)中任一极小场 $v_j$ 和 $Z_j=\nabla A_{T_j}(v_j)$。同样有 $v_j\to v_F$ 的上述两种收敛，$Z_j\to Z_F$ 于有界域的 $L^p$，$1\le p<3/2$。极限对 $F=0$ 满足 $\|v_0\|_{3/2,\infty}\le K\|\rho\|_{\rm TV}$。一般窗下与它之差有
$$
         \int_{\mathbb R^3}
             (|Z_0|+|Z_F|)|Z_F-Z_0|^2<\infty .                     \tag{2}
$$

## 截断势

以下反复使用两个基本估计。若 $f\in L^{p,\infty}$，$p>1$，则对有限体积集和 $1\le q<p$，
$$
       \int_E |f|^q\le K_{p,q}\|f\|_{p,\infty}^q |E|^{1-q/p}.
                                                                    \tag{3}
$$
直接按水平集积分。球极大函数 $\mathcal M|f|$ 保持同一弱界，因在高度 $s$ 的测试可先删去 $|f|\le s/2$ 的部分，对余部用极大函数弱一次界及 (3)。

若 $\varphi$ 有局部可积弱梯度，$\nabla\varphi\in L^{3,\infty}$，令 $E_M=\{\mathcal M|\nabla\varphi|>M\}$。取 $\varphi^M$ 为在 $E_M^c$ 上与 $\varphi$ 几乎处处相同的全局 $K M$-Lipschitz 延拓。确实对任两 Lebesgue 点，均值振荡的球 Poincaré 界沿二分半径求和给
$$
      |\varphi(x)-\varphi(y)|\le
       K |x-y|\,[\mathcal M|\nabla\varphi|(x)+\mathcal M|\nabla\varphi|(y)].
$$
再用下包络延拓即可。于是 $\nabla\varphi^M=\nabla\varphi$ 几乎处处于该好集，且
$$
    |E_M|\le K M^{-3}\|\nabla\varphi\|_{3,\infty}^3,\qquad
    \|\nabla\varphi^M\|_{3,\infty}\le K'\|\nabla\varphi\|_{3,\infty}.
                                                                    \tag{4}
$$
这里只用了 Sobolev 函数的弱梯度在同值集合上相等。若 $\nabla\varphi\in L^3$，则 $M^3 |E_M|\to0$，由极大函数强三次界。

## 统一弱界下的唯一性

更一般地，取同一 $\rho$ 的两份解 $(v_i,Z_i)$，窗为 $F_i$。记 $w=v_1-v_2$，$H=F_1-F_2$，$Z_1-Z_2=H+\nabla\varphi$。则 $w$ 无散，逐点有
$$
    w\cdot(Z_1-Z_2)\ge (3c_*/2)(|Z_1|+|Z_2|)|Z_1-Z_2|^2 .
                                                                    \tag{5}
$$
用支在 $B_{2R}$、在 $B_R$ 为一、梯度至多 $K/R$ 的非负切口 $\chi_R$。以 $\chi_R(\varphi^M-m_R)$ 测试 $w$，其中 $m_R$ 是 $\varphi^M$ 在 $A_R=B_{2R}\setminus B_R$ 的均值。此有界支撑 Lipschitz 测试可用磨光逼近。得到
$$
 \begin{aligned}
 \int_{E_M^c}\chi_R\, w\cdot(Z_1-Z_2)
     ={}&\int_{E_M^c}\chi_R\, w\cdot H
        -\int_{E_M}\chi_R\,w\cdot\nabla\varphi^M\\
        &-\int_{A_R}(\varphi^M-m_R)\, w\cdot\nabla\chi_R .
 \end{aligned}                                                       \tag{6}
$$
首项绝对值有界，第二项由 (3) 至多 $K M|E_M|^{1/3}$。末项用
$$
    R^{-1}\|w\|_{L^{6/5}(A_R)}
               \|\varphi^M-m_R\|_{L^6(A_R)}
      \le K R^{-1/2}\|w\|_{3/2,\infty}
                             \|\nabla\varphi^M\|_{L^2(A_R)}
      \le K'
$$
由 (3)、(4) 和环带 Sobolev 不等式。$K'$ 与 $M,R$ 无关。先送 $M$ 后送 $R$，用 (5) 得 (2) 对任二解成立。因而 $\nabla\varphi\in L^3$。

现在再用 (6)。第二项趋零，且 $\nabla\varphi^M\to\nabla\varphi$ 于 $L^3$，因坏集体积和 $M^3 |E_M|$ 均趋零。末项在送 $M$ 后至多 $K\|w\|_{3/2,\infty}\|\nabla\varphi\|_{L^3(A_R)}$，送 $R$ 也消失。故
$$
               \int w\cdot(Z_1-Z_2)=\int w\cdot H .
                                                                    \tag{7}
$$
若 $H=0$，(5) 即给两解一致。两次使用 (6) 的次序避免假设临界弱空间乘积先验可积。


## 光滑源列的极限

先用原模型的 $T_j$ 逼近。[磁通弱界 (3)](lorentz.md#结论)给 $\|v_j\|_{3/2,\infty}$ 一致有界，由同页 (5) 有
$$
                 |Z_j|\le K\big(\sqrt{|v_j|}+T_j^{-1}|v_j|\big).
                                                                    \tag{8}
$$
故 $Z_j$ 在每个有界域有共同的 $L^p$ 界，$1<p<3/2$。将 $u_j$ 常数取到单位球均值为零，按局部 Poincaré 和 Rellich 抽出 $u_j\to u$ 几乎处处，$Z_j\rightharpoonup Z=F+\nabla u$ 局部弱 $L^p$。在 (8) 中第二项趋零于局部 $L^p$，第一项有全局弱三次界，故 $Z\in L^{3,\infty}$。例如对任一有界可测集 $E$，取极限得 $\int_E|Z|\le K |E|^{2/3}$，再用于各水平集的有界截断即可。

以下证明 $Z_j\to Z$ 局部依测度成立。取 $u^M$ 为上面的 Lipschitz 延拓，$Z_j^M=F_j+\nabla u^M$，$\nu_j^M\in\partial G_{T_j}(Z_j^M)$。可沿径向取右导数给可测选择。因 $G_{T_j}(z)\to c_*|z|^3$ 局部一致，极限可微，任一次梯度选择在紧集上都一致趋于极限导数。证明只须用稍大紧集的一致有界性再对收敛点列传递支撑不等式。因此固定 $M$ 有
$$
                 \nu_j^M\longrightarrow
          \nu^M=3c_*|F+\nabla u^M|(F+\nabla u^M)
$$
于局部 $L^\infty$。取非负紧支光滑 $\chi$，用 $\chi\,\operatorname{clip}_k(u_j-u^M)$ 测试 $\operatorname{div}v_j=\rho_j$，其中 $\operatorname{clip}_k$ 截到 $[-k,k]$。可作此测试，因为固定 $j$ 时 $v_j$ 局部平方可积，$\rho_j$ 光滑。记 $D_j^k=\{|u_j-u^M|<k\}$。由 (3)、[双副本单调性 (5)](lorentz.md#凸结构)，
$$
 \begin{aligned}
    c\int_{D_j^k}\chi\,d_{T_j}(|Z_j-Z_j^M|)
       &\le K_\chi k
                 -\int_{D_j^k}\chi\,\nu_j^M\cdot(\nabla u_j-\nabla u^M).
 \end{aligned}                                                       \tag{9}
$$
右边最后一项在 $k$ 避开至多可数个水平时趋于对应的 $u,\nu^M$ 积分，因指标强收敛于每个局部有限次幂，$\nabla u_j$ 局部弱 $L^p$。随后送 $k\downarrow0$，此项消失，因为在 $\{u=u^M\}$ 上两者的梯度几乎处处相同。另一方面 $D_j^k$ 在 $\{u=u^M\}$ 上趋于全集，且 $Z_j^M\to Z$ 在该集上一致至零误差。$d_{T_j}(s)$ 于 $s$ 的每个正下界上都有一致正下界。因此 (9) 给 $Z_j\to Z$ 在此集上局部依测度收敛。最后送 $M\to\infty$，由 (4) 即得全局部结论。

由紧集上的次梯度收敛，$v_j\to v=3c_*|Z|Z$ 也局部依测度成立。用共同弱界和 (8) 即得两项所述局部强收敛。对 $v_j$ 的 Schwartz 有界窗族另用 (3) 逐倍径壳求和，得到强缓增分布收敛。于是 $\operatorname{div}v=\rho$，$v$ 继承共同弱界。唯一性除去所有子列，并给关于 $F$ 的 (2)。取 $\rho_j$ 为 $\rho$ 的任意光滑化，便得存在性。

## 独立于磁源假设的读法

为使 (1) 的存在不依赖于实际 GG 是否满足小源条件，可在上述证明中代入
$$
              A_T^\circ(v)=a_*|v|^{3/2}+T^{-1}|v|^2 .
$$
它有[增长 (4)](lorentz.md#凸结构)，满足该页所需的双副本二差，因为 $x^{3/4}$ 在非负轴凹且次可加，对 $|v\pm w|^2$ 先取平均即可。其共轭局部一致趋于 $c_*|z|^3$。故一切证明原样成立。对一列任意测度 $\rho_j$，每个 $j$ 选足够细的光滑化和足够大的参数，使相应光滑源解在半径 $j$ 的球中以 $L^1$ 误差 $1/j$ 逼近该测度的解。这由刚证的固定测度收敛保证，且可使光滑表对原表的有界 Lipschitz 距离小于 $1/j$。对该对角列再用同一证明及 (3) 即得所述一般测度稳定性。
