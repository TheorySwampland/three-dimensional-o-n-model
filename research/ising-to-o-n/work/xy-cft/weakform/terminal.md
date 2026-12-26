# 将截面推到无穷的热损失与模共轭

**研究推导，待复核。** 在[物理单磁测试](probe.md)的三维零场自由 XY 和 W 下，仍记
$$
        H_0=P_u,\quad Q_0=P_{y^2},\quad
        A_x=e^{-ixH_0}e^{-iQ_0/x},\quad J_x=A_x J A_x^*
                                   \qquad(x\ne0).
$$
$J$ 为右楔模共轭。取[外楔交的过去整锥](../atlas/detector.md#结论) $\mathcal N=\bigvee_{L>0}\mathcal N_L$，标准投影为 $s$。以 $j$ 表示 $s\mathcal N s$ 在 $s\mathcal H$ 中的模共轭，延拓到 $(1-s)\mathcal H$ 为零，故 $j^2=s$。不要求 $s=1$。

## 单一终端

对任意物理向量 $\zeta$ 有扩展非负实数的等式
$$
 \boxed{\begin{aligned}
   D_\infty^0[\zeta]&:=\sup_{T>0}D_T^0[\zeta]\\
      &=\frac1{2\pi}\int_0^\infty
         \big(\|(j-J_x)A_x J\zeta\|^2+
                         \|(1-s)A_x J\zeta\|^2\big)\frac{dx}{x^2}\\
      &=\frac1{2\pi}\int_0^\infty
         \left(\|(jJ)e^{itQ_0}\zeta-
                          e^{-2iH_0/t}e^{-itQ_0}\zeta\|^2
                    +\|(1-s)J e^{itQ_0}\zeta\|^2\right)dt .
 \end{aligned}}                                                      \tag{1}
$$
这里 $D_T^0$ 是[热步损失 (4)](probe.md#横向自由因子)。特别，对于一枚[实际磁窗](probe.md#物理测试)，上式有限即给全阶磁共形，$\zeta$ 可用该文的 $\xi$ 或模带中点。此条件强于已知的加权可和性输入，意义在于不再有变化的模共轭和二重积分。尚未证明有限。

## 退化部的弱极限

当 $L\to+\infty$ 时，
$$
                    J_L\longrightarrow j\qquad\text{弱算子拓扑}.
                                                                    \tag{2}
$$
事实上设 $\Delta_L$ 为 $\mathcal N_L$ 的模算子，
$G_L=(1+\Delta_L)^{-1}$。由[递增的实空间与图第一槽](../atlas/detector.md#有界读数)，$G_L$ 强趋 $G=1-s+s(1+\Delta_{\mathcal N,s})^{-1}$，$\Delta_{\mathcal N,s}$ 为标准部分的模算子。$G$ 在零处无原子，在一处的投影为 $1-s$。对标准实空间 $E_L=\overline{(\mathcal N_L)_{\rm sa}\Omega}$，实正交投影为
$$
             P_{E_L}=G_L+J_L\sqrt{G_L(1-G_L)}.
$$
由 Tomita 图公式即得，例如在实 Hilbert 空间上用 $S_L=J_L\Delta_L^{1/2}$ 验证右边自伴、值域在 $S_L$ 的不动点且在该处恒等。$E_L$ 递增，极限投影有相同公式，模共轭改为 $j$。所以 $J_L$ 在 $\sqrt{G(1-G)}$ 的像上强趋 $j$，这份像在 $s\mathcal H$ 稠密。

对 $\eta\in(1-s)\mathcal H$，$\|(1-G_L)\eta\|\to0$，因 $G_LJ_L=J_L(1-G_L)$，得 $G_L J_L\eta\to0$。$G$ 的像稠密，故 $J_L\eta$ 弱趋零。这给出 (2)，其中退化部一般不能换成强收敛。又 $J_{-L}=J J_L J$，故负轴的弱极限为 $J j J$。

## 先做 Poisson 积分

令 $Y_T(z)=F^0_{\bar z}(T)^* F^0_z(T)$，$\Re z>0$。由[物理热步](probe.md#横向自由因子)知这是范数至多一的全纯函数，在虚轴 $x\ne0$ 取值
$$
      Y_T(ix)=U_x(T)^*U_{-x}(T)
                    =A_x^* J_{xe^T} A_x J .
$$
按 (2) 取弱极限，得
$$
 Y(ix)=
  \begin{cases}
      A_x^* j A_x J &x>0,\\
      A_x^* J j J A_x J &x<0.
  \end{cases}                                                       \tag{3}
$$
两者满足 $Y(-ix)=Y(ix)^*$。由各标量配对的 Poisson 公式和支配收敛，内部也有弱极限 $Y(z)$，全纯且收缩，边界为 (3)，在每个非零点按弱配对连续到边。对正实 $b$，
$$
  \frac{\|\zeta\|^2-\langle\zeta,Y(b)\zeta\rangle}{2b}
    =\frac1{\pi}\int_0^\infty
        \frac{\|\zeta\|^2-\Re\langle\zeta,Y(ix)\zeta\rangle}
                       {b^2+x^2}\,dx .
$$
左侧在取 $T\to\infty$ 以前随 $T$ 不减，由 $F_b^0$ 的热步乘法和收缩。它也随 $b\downarrow0$ 不减，由[实时间正积分](outward.md#解析边界)的物理版。两重上确界可交换，故左侧在 $b\downarrow0$ 给 $D_\infty^0$。右侧单调收敛，展开分子的平方差即得 (1) 第一积分。第二式换 $t=1/x$ 并用 $j e^{-ixH_0}=e^{ixH_0}j$。后一关系由[整锥沿过去平移的 Borchers 关系](../atlas/detector.md#递增性与退化部)的模共轭部分，$s$ 也与所有平移交换。特别在 $x>0$ 有
$$
                     Y(ix)=e^{iQ_0/x}e^{2ixH_0}(jJ)e^{iQ_0/x}.
$$
两侧的正相位都要保留。

## 非零边界点的二次矩比较

记 $V=\operatorname{Dom}\sqrt{H_0}\cap\operatorname{Dom}\sqrt{Q_0}$ 和
$q_v(t)=Q_0[e^{itH_0}v]$。若 $v\in s\mathcal H$ 且 $v,jv\in V$，则
$$
        \boxed{\qquad
                q_v(r)+q_{jv}(t)\ge\tfrac12(r+t)^2 H_0[v]
                                      \qquad(r+t\ge0).
               \qquad}                                              \tag{4}
$$
先说 $r=t=x>0$。取单位 $v$，$u=J A_x^* v$，$Y(ix)u=A_x^*jv$ 也是单位向量。对小实 $a$ 置 $D=A_{x+a}A_x^*$，则
$$
 \begin{aligned}
  \langle Y(ix)u,Y(i(x+a))u\rangle&=\langle D jv,j Dv\rangle,\\
  D&=e^{-i(x+a)H_0}
               e^{i(1/x-1/(x+a))Q_0} e^{ixH_0}.
 \end{aligned}
$$
对 $w=v,jv$，有 $\|(D-1)w\|=o(\sqrt{|a|})$，且
$$
      \langle w,(D-1)w\rangle=ia(q_w(x)/x^2-H_0[w])+o(|a|).
$$
这由形式矩及[平移保持根号半径域](curvature.md#把下界用在整条平移轨道上)逐因子得到，积的交叉误差是两个小量之积。因 $j$ 反线性、在标准部分为对合，故标量边值
$$
      \langle Y(ix)u,Y(i(x+a))u\rangle
       =1-ia\big((q_v(x)+q_{jv}(x))/x^2-2H_0[v]\big)+o(|a|).
$$
括号非负。为直接看符号，记 $f(z)=\langle Y(ix)u,Y(ix+z)u\rangle$，括号为 $c$。由 Cauchy–Riemann 方程， $\Re f'(b)=\partial_y\Im f(b+iy)|_{y=0}$。由虚部的 Poisson 公式，右侧在 $b\downarrow0$ 趋于 $-c$，用边值 $-ca+o(|a|)$ 及核导数 $2ba/(\pi(b^2+a^2)^2)$ 即得。故 $1-\Re f(b)=cb+o(b)$，收缩性给 $c\ge0$。还可将 $c$ 写成 $\pi^{-1}\int_{\mathbb R}(1-\Re f(ia))\,da/a^2$。

现对 $e^{i(r-t)H_0/2}v$ 用刚证的比较，取 $x=(r+t)/2$，得到 $r+t>0$ 的 (4)。当 $r+t<0$，**须将 $j$ 和标准投影分别换成 $J j J$ 和 $J s J$**，也就是使用 (3) 的负轴。故对原 $j$ 的 (4) 限于 $r+t\ge0$，零时右边为零。对另一半没有假定未来锥和过去锥的标准部分相同。
