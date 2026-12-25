# 非高斯复返场的远腿，单个共形子列的最低磁层

**研究推导，待复核。** 用[按磁化率划环的格点投影](mass.md)。先在已知的非高斯复返场得到远腿系数和奇磁词的定量首项。若另取任一给出共形场的格距子列，则最低奇能层恰有一份内部向量，不需要先假设径向谱紧。

## 对非高斯复返场的结论

取[严格复返指数](../../non-gaussianity/recurrence/strict.md)所得的三维自由 XY 在 $\beta_\chi$ 的一份场 $\Phi$。用实分量二点 $C(y)$ 及其盒质量和单位
$$
     X(t)=\int_{Q_t} C(y)\,dy,\qquad
     A(t)=(X(t)/t^3)^{1/2},\qquad Q_t=[-t,t]^3 .
$$
此处 $X(t)=t^{p+o(1)}$、$C(y)=|y|^{p-3+o(1)}$ 在趋零和趋无穷两端均成立，$1<p<2$。以下推导也适用于任一具有无接触幂律二点 $C(y)=|y|^{-2\Delta}$、$0<2\Delta<3$ 的 XY 子列，不要求高阶伸缩协变。

以 $\Phi(su)/A(s)$ 作尺度 $s$ 的每条腿，位置 $u$ 及窗均在单位坐标中取。用[格点版的两类端词](odd.md#结论)，分离点只在磁矩意义下使用。对每个内端奇词 $F_r$ 及每个 $j=1,2$，有极限
$$
   \Gamma_r^j(F_r)
       = A(r)\lim_{|y|\to\infty}
                  \frac{\langle F_r\Phi^j(y)\rangle}{C(y)} .
   \tag{1}
$$
对每个外端奇词 $H_R$ 有
$$
 \left|\frac{A(r)}{A(R)}\langle F_r H_R\rangle
    -\sum_j\Gamma_r^j(F_r)
            \frac{\langle\Phi^j(0) H_R\rangle}{A(R)}\right|
       \le C_0[1+\log(X(R)/X(r))]^{-c}.
 \tag{2}
$$
常数与尺度无关，取 $R/r$ 充分大。特别当固定一个端的尺度而另一端向外或向内退去时，误差为 $O((\log(R/r))^{-c})$。复返场的高阶矩未必伸缩协变，故这里的端系数保留尺度标签。

对半径 $r,h$ 的两个内型奇词也有[格点相对估计 (2)](mass.md#结论)的连续版，用 $A,X,C$ 换掉 $a,X,g$，去掉 $L_y$ 下取整和下限一。特别在固定 $r,h$ 后沿任意方向 $|y|\to\infty$，余项为 $O((\log |y|)^{-c})$。

**过极限。** 沿所取格距 $a$，以 $z(a)$ 乘原自旋。对固定 $s>0$，有
$$
     z(a)a_{\lfloor s/a\rfloor}\to A(s).
$$
这是二点位移测度收敛与盒边界零质量的直接结果。对于固定端词，用[分离解析图](../../ward/flux/chart.md)处理各个分离点，用磁矩收敛处理重叠窗。出现两类端词混合时，可先把窗内两两靠近的部分删掉，余项由分离核收敛。删除代价由逐颜色 Wick 控制，在每个配对中，窗与固定点间的跨端核一致有界，窗间直接配对无对角质量，非直接配对的两窗位置边缘均受均匀体积测度控制。故可令删除带宽趋零。同样允许外端一条定点腿和内端任意重叠窗。

固定 $r,F_r$。格点 $\gamma_{\lfloor r/a\rfloor}^j$ 一致有界，先取任一聚点。对每个固定且充分远的 $y$ 用[单腿相对估计 (8)](mass.md#单个外点及两个自旋团)。由分离二点收敛，$a L_{[y/a]}$ 趋于
$$
    L(y)=\frac{|y|_\infty}
                  {(1+\log_+(A(|y|_\infty)^2/C(y)))^2}.
$$
只在 $C(y)>0$ 时使用。保留严格的几何余量，必要时减小一次支撑比例常数。因 $L(y)=|y|^{1+o(1)}$ 在无穷远成立，$X(L(y))\to\infty$。于是每个聚点都是 (1)，得到原列系数收敛。再将[两项格点结论](mass.md#结论)传给固定位置即得 (2) 及相对版。给定的每个位置都用同一列系数，并未要求关于 $y$ 先有一致的格距收敛速度。

## 只假定共形子列时

现在取一条格距子列，假定沿它有[磁场输入 M](../../ising-iii/pair.md#结论与适用范围)，包括分量归一 $C(y)=|y|^{-2\Delta}$。记 $\mathscr D_s F$ 为对每条磁腿作 $\Phi(x)\mapsto s^\Delta\Phi(sx)$。在单位球内取任意奇磁词 $F$，球外取奇词 $H$，可先取与球面有正间隔且避开零和无穷远的互离点。由 (1)、(2) 和共形反演，
$$
 \left|s^{-\Delta}\langle(\mathscr D_s F)H\rangle
   -\sum_j \langle F\,\Phi^j(\infty)\rangle
                 \langle\Phi^j(0) H\rangle\right|
    \le C_{F,H}(1+|\log s|)^{-c},
 \quad
 \Phi^j(\infty)=\lim_{|y|\to\infty}|y|^{2\Delta}\Phi^j(y).
 \tag{3}
$$
无穷远记号仅指所列磁矩。这里 $A(s)=A(1)s^{-\Delta}$，把两端腿换回原单位时所有 $A(1)$ 正好消去。单有各阶伸缩律也已给出 (3) 的远腿版本，反演只用来识别无穷远与球心。

为读出径向谱，取磁词生成的反射正空间 $\mathcal H$，内积为 $\langle \Theta F\,G\rangle$，$\Theta$ 是关于单位球的反演并共轭。正性由共形换图化为平面反射正性，点态向量由互离点的反射核连续性获得。只用互离且非零的点词生成即可，窗的重叠部分由 Wick 和局部可积性去掉。归一伸缩 $S(s)[F]=[\mathscr D_sF]$ 在此空间是自伴收缩。事实上它在原测度的普通二次范数中等距，与 $\Theta$ 交错为逆作用，故在径向预空间上对称。迭代
$$
    \|S(s)v\|^2_{\rm rad}
       \le\|v\|_{\rm rad}\|S(s^2)v\|_{\rm rad}
$$
并用普通二次范数作末端上界，得径向收缩。此处可先对窗词做，再取点极限。强连续性由矩连续与稠密性给出，故 $S(s)=s^D$、$D\ge0$ 自伴。无需把空间先识别为球面条件变量的二次空间。单磁态 $m_j=[\Phi^j(0)]$ 可由二点核连续逼近，正交归一且 $D m_j=\Delta m_j$。

用 $H=\Theta F$。奇词至少有一条跨端腿，故 $\langle[F],s^D[F]\rangle=O_F(s^\Delta)$。偶词去真空后至少有两条跨端腿，故相应估计为 $O_F(s^{2\Delta})$，见[跨组配对](../../os/cluster.md)。谱定理和稠密性于是给出
$$
      D_{\rm odd}\ge\Delta,\qquad
      D_{\rm even}\big|_{\Omega^\perp}\ge 2\Delta.
$$
在奇空间，$s^{D-\Delta}$ 强趋于 $E_D(\{\Delta\})$。式 (3) 对稠密的两词给出这个投影，故
$$
     \boxed{\quad E_D(\{\Delta\})=\sum_{j=1}^2 |m_j\rangle\langle m_j|.\quad}
     \tag{4}
$$
这就从一条共形子列得到[电荷论证](../../ising-iii/contact.md#通量与局部作用)的最低磁层单纯性。还可在任一固定奇磁词 $v$ 上读出
$\|E_D((\Delta,\Delta+\epsilon])v\|^2\le C_v\epsilon^{c_v}$，只需取 $s=e^{-1/\epsilon}$。这不是算子范数的谱隙估计。

对照 [Huang 修订稿，引理 35.3](https://hexagonmath.org/2612.02399v2) 的 Ising 奇层正谱隙，以及 [Ising II 径向半群](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/unique-cft-lean/output/UniqueCFT/Conformal/Radial/Semigroup.lean)的球面模型。这里用较弱的磁词反射空间，尚无全记录的跨壳密度界，也未由 (4) 证明非零应力。
