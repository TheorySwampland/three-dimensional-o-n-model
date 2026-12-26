# 保留整数单极和真实细面涨落的联合极限

**条件定理，研究推导待复核。** 取[周期二次势的中心点单极](site.md)在 $\tau=0$，并加上[全列真谐波与流](../current/harmonic.md)的磁极限、共形、柱界和单镜恢复条件。以下同时比较单个细胞的带荷端点、穿过整个粗面的实际通量、逐细面总和及其局部投影。

## 结论

取 $x_{j,R}/R\to x_j$，目标位置互异。外荷 $b_j$ 全放在各自的中心细胞 $\bar x_{j,R}$，用正测度
$$
        \widehat\mu_R
          =\left(\prod_j u_{|b_j|}(R)^{-1}\right)\mu_R .
$$
即每点的完整乘子为 $z^{-b_j^2g_0}/u_{|b_j|}(R)$。总质量用无荷真空分母，不中性时按零计。记 $A_e$ 为穿面总磁通除以 $2\pi$，$J_R^{\rm cr}(H)=(H^R,A)$。
沿用 $J_R,J_R^{\rm loc},K_R$，令
$$
           B_R(H)=s_R^{-1}(J_R(H)-J_R^{\rm loc}(H)),
                   \qquad s_R=\sqrt{c k/R}\longrightarrow\infty .
$$
$B_R$ 只读各块中的无散磁通。令 $C_\square$ 为单位正方形上 Dirichlet 解 $-\Delta\psi=1$ 的积分，
$$
        C_\square=\frac{64}{\pi^6}
                  \sum_{m,n\ge1\ {\rm odd}}\frac1{m^2n^2(m^2+n^2)}>0 .
$$

对任意光滑紧支一形式 $F,H,G$，
$$
 \boxed{\begin{aligned}
   &\lim_{R\to\infty}\widehat\mu_R
          \left(\exp\{iJ_R^{\rm cr}(F)+iJ_R^{\rm loc}(H)+i B_R(G)\}\right)\\
    &\qquad=\mathcal Z_{\mathbf b}(\mathbf x;F+H)\,
        \exp\left\{-\frac{C_\square}2
           \int\operatorname{curl}G\cdot\operatorname{curl}G\right\}, \\
   &\lim_{R\to\infty} e^{K_R(H,H)/2}
             \widehat\mu_R(e^{iJ_R(H)})
                    =\mathcal Z_{\mathbf b}(\mathbf x;H).
 \end{aligned}}                                                      \tag{1}
$$
两个极限在有限组窗的复参数上局部一致，包含全部固定阶响应，允许流槽穿点。首行把投影磁通和穿面磁通识别成同一个随机分布，并得到独立的白噪声旋度。第二行须用准确 $K_R$，不能仅从其首项作指数减除。

## 复源传递

记 $U_R=\prod_j u_{|b_j|}(R)$。由真谐波的正则变化，$U_R^{-1}$ 至多按 $R$ 的固定幂增长。取[平行余弦表示](site.md#记号与比较)并写
$$
       Y_R(H)=\sum_p (b_p(H)-H^R_{e(p)})l_p .
$$
各系数为 $O(R^{-2})$。按[去掉平行标签的估计](../current/mesh.md#实相位与任意固定个磁窗)，对 $\nu_R/U_R$ 这份正测度，实窗有
$$
  \frac1{U_R}\nu_R\{|Y_R(H)|\ge u\}
         \le \min\{C,C R^{C'} e^{-u\sqrt{R\log(2+R)}}\}.
$$
第一项用分离磁点的归一上界。因此对固定复紧集有
$\|e^{iY_R(H)}-1\|_p=O_p(\sqrt{\log(2+R)/R})$，每个固定 $p$ 均成立。与[逐荷全剂量界](../current/exponential.md#结论)及[真谐波的全列识别](../current/harmonic.md)合用，证明 (1) 的 $G=0$ 部分及第二行。

有 $B_R(G)$ 时，在[块内复平移](site.md#余下的块内部分)中取 $u=Qh(G)/s_R$，其余测试均与 $u$ 正交。平移变更的跳跃校正仍趋于一，$w=(P-Q)h(G)/s_R$ 可按同一估计去掉。于是只多出
$$
              \exp(-K_R(G,G)/(2s_R^2))+o(1) .
$$
这里使用 $K_R(G,G)/s_R^2$ 在复紧集有界，见下节。

## 方块上的接触常数

证明
$$
              \lim_R s_R^{-2} K_R(G,G)
                       =C_\square\int \operatorname{curl}G
                                                  \cdot\operatorname{curl}G .
                                                                    \tag{2}
$$
由极化只需实窗。在每块中心 $y$ 取一阶 Taylor 多项式，零次及一阶对称部分是梯度，积分后被 $P$ 完全消掉。余项的每键绝对值至多 $C/(kR^3)$，共 $O(k^3R^3)$ 键，乘 $\sqrt c/s_R$ 后二阶范数为 $O(R^{-1})$。留下的是 $\tfrac12 B\times(x-y)$，$B=\operatorname{curl}G(y)$。立方群对称性使每块的投影能量为 $|B|^2$ 乘同一常数。

取 $B=e_3$ 为第三个坐标向量。自由梯度最佳逼近可以先沿第三方向平均势，不增加水平误差，并消除垂直误差。故只需算一片，乘 $k$。在 $k$ 个点宽的二维方格中，记 $d_1$ 为逐小方格环量，$L_D=d_1d_1^*$ 为 $(k-1)^2$ 个小方格上的 Dirichlet Laplace 矩阵。无散投影是 $d_1^* L_D^{-1}d_1$，因格盘可缩。每个环量为 $a^2$。于是每块在乘 $c$ 前的能量是
$$
   k a^4 \mathbf1^{\mathsf T}L_D^{-1}\mathbf1
               = \frac{k}{R^4}
                  \left(k^{-4}\mathbf1^{\mathsf T}L_D^{-1}\mathbf1\right).
$$
括号中的极限为 $C_\square$。用单位向量 $\sqrt{2/k}\sin(\pi m j/k)$ 对角化，一维与常数的内积为奇 $m$ 时的 $\sqrt{2/k}\cot(\pi m/(2k))$，偶 $m$ 时为零。特征值为 $4\sin^2(\pi m/(2k))$。两方向相加后每项趋于所列级数项，并由同一项的常数倍支配。连续方形的正弦级数也给这个值。取块中心的 Riemann 和即得 (2)。

## 随机分布与单位荷

以上估计对固定紧支盒中 $C^2$ 范数至多一的窗有共同常数。具体地，[块内投影 (1)–(3)](../current/shift.md#块内投影)只需一阶差商，粗流取 $C^{0,\alpha}$ 界，(2) 的余项只用二阶导数。Cauchy 公式给三种读数在全列的二阶矩界 $C\|H\|_{C^2}^2$，以及相应的任意固定高矩界。故 (1) 首行也有 $H^{-s}_{\rm loc}$ 上的联合弱收敛，$s>7/2$。确实在各紧盒乘一固定光滑截断，按周期 Fourier 模求和，频率 $m$ 的期望平方至多 $C(1+|m|)^4$，对每个 $7/2<s'<s$ 有一致 $H^{-s'}$ 二阶矩。紧嵌入及逐盒取列给出紧性，有限组窗识别全极限。总质量趋零时结论照常成立。两流差 $J_R^{\rm loc}-J_R^{\rm cr}$ 在上述局部负阶范数下也以任意有限阶均值趋零，可按各模先用 (1) 的导数，再取可和控制。

对 $H=d\xi$，每个 $R$ 有 $B_R(H)=0$，$J_R(H)=J_R^{\rm loc}(H)=J_R^{\rm cr}(H)=-\sum_j b_j\xi(x_{j,R}/R)$，以各块中心作为粗坐标。于是 (1) 有[逐荷 Ward 和三点定标](../current/harmonic.md#结论)，并在去掉独立噪声后有[带接触的球面延拓](../current/sphere.md)。单个细胞内合并成一枚荷 $b$，在原格用其自身平方自能。高荷仅就互异宏观点作 (1)。在这个构造中物理电荷发散，标量势在一个粗块内有指定的周期结构。这里尚未用同样的结论替换齐次模型。
