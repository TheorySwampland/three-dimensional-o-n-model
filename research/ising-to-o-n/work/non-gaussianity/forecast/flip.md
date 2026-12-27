# 由奇指标恢复远处的留轴二荷预测

**研究推导，待复核。** 取[单轴 Walsh 变换](../fock/walsh.md#只变换一根轴)的三维最近邻零场单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 的原温度周期选态、W 及 $3/2<\rho<2$ 宽二荷纪录上的共同分离子列。沿用时间无限、横向偶周期的圆柱，先送柱宽，再送格距。

一份奇指标可以按[面窗的一步翻转](../fock/odd.md#偶指标与奇指标间的一步)抽出不同的偶指标。下面把[二荷双相判别式](../fock/phase.md#两个实参数)用于两个**微观**的翻转位置。它们允许相等，亦无需先分开。面窗与远处磁腿的归一二点很小时，不同抽法得到的远处二荷预测在均方下靠近。

## 记号及结论

取纵轴 $e$、正交单位轴 $j$，记 $X=\sqrt{2/g_R}\,s^e,\ Y=\sqrt{2/g_R}\,s^j$。选开正侧的固定一点 $x$。用 $a=[1]$ 记真空，$[\,\cdot\,]$ 为从正侧抵达零层的 Walsh 向量，$d\lambda$ 为横向先验乘指标计数。对偶指标 $S$ 写
$$
 \begin{aligned}
       m_S&=[Y(x)]_S/a_S,\qquad
       d_S=[D(x)]_S/a_S,\qquad
       q_S=2d_S/\alpha+m_S^2,\\
       D(x)&=((s^e(x))^2-(s^j(x))^2)/b_R,\qquad
       h=G(x-\vartheta x).
 \end{aligned}
$$
按[留轴的正半定性](../blocktilt/reservoir.md#结论)，在 $a^2d\lambda$ 下各量有全部固定阶矩界，$q$ 的负部在各该范数趋零。

$f$ 为零层非负非零光滑紧支窗，亦可为固定方片指示乘常数。用 $R^{-2}$ 面元。将 $f$ 乘常数使 $G(f,f)=1$。记
$$
 \begin{gathered}
    X_f=\sum_i w_i\sigma_i,\qquad
    w_i=R^{-2}\sqrt{2/g_R}\, f(i/R)|s_i^e|,\qquad
    \sigma_i=\operatorname{sgn}s_i^e,\\
    (L b)_S=\sum_i w_i b_{S\triangle\{i\}},\qquad
    P=L a,\qquad W=[X(x)],\qquad
    g=\|P\|_2^2\longrightarrow1,\qquad
    \delta=G(x,f)/\sqrt h\le1 .
 \end{gathered}
$$
$P,W$ 都是非负奇向量。最后一个不等式由反射内积得出。

按 $P_T^2\,d\lambda/g$ 抽奇指标 $T$ 和横向真值，给定后以
$$
                  p_i=w_i a_{T\triangle\{i\}}/P_T
$$
独立抽两次 $i,l$，记 $S=T\triangle\{i\},\ S'=T\triangle\{l\}$。用 $\mathbb E_*$ 表这份联合律。则
$$
 \boxed{\begin{aligned}
       \limsup_R\mathbb E_* |m_S-m_{S'}|^2 &=0,\\
       \limsup_R\mathbb E_*|q_S-q_{S'}|
                                      &\le C_x\sqrt\delta ,\\
       \limsup_R\mathbb E_*|q_S-q_{S'}|^2
                                      &\le C_{x,\epsilon}\,\delta^{2/3-\epsilon}
                                             \qquad(0<\epsilon<2/3).
 \end{aligned}}                                                     \tag{1}
$$
常数不依赖归一后的 $f$。给定奇记录时 $q_S$ 的最优均方预测就是 $L(aq)/P$，其误差平方期望恰是末行左端取上极限前的一半。$d_S$ 也有同样结论。特别可逐枚应用于有限个方向，再极化为矩阵。

## 一步翻转下的矩

任意偶记录函数 $b$ 满足
$$
    \mathbb E_* |b_S|^p
        =g^{-1}\int a_S(L^2a)_S |b_S|^p\,d\lambda
        \le g^{-1}\|L^2a\|_2
                       \bigg(\int a_S^2 |b_S|^{2p}\,d\lambda\bigg)^{1/2}.
                                                                    \tag{2}
$$
这里 $\|L^2a\|_2^2\to3$，同理 $\|L^3 a\|_2^2\to15$，见[同一张面上的磁高斯矩](../fock/odd.md#面窗极限)。故三份偶读数保持全阶界，$q$ 的负部和各项已知的偶面逼近误差都可以转移。只要求依概率转移时，用 (2) 于示性函数。

为证 (1) 首行，先在 $x$ 附近以固定光滑小概率窗 $\eta$ 代点，写 $m^\eta$。按[横向条件高斯律](../fock/even.md#横向条件律)，在 $a^2d\lambda$ 下以二阶范数有
$$
        (m^\eta)^2=\nu\!\left[Y(\eta)^2-
                   G(\eta,\eta)+G(\eta,\vartheta\eta)\right]+o(1).
$$
用 $L^2a$ 测试，得 $\mathbb E_* (m_S^\eta)^2\to G(\eta,\vartheta\eta)$。确实 $L^2$ 就是零层乘 $X_f^2$，两轴的极限独立。另有
$$
        \mathbb E_* m_S^\eta m_{S'}^\eta
             =g^{-1}\|L[Y(\eta)]\|_2^2
             \longrightarrow G(\eta,\vartheta\eta).
$$
令窗缩到点，真空律下的二阶逼近用反射二点，四阶逼近用[点预测的插值](../blocktilt/reservoir.md#在带内消掉横向平方)，再由 (2) 得首行。$m^2$ 的差也在任意固定阶范数趋零。

## 逐格的四份向量

写 $T'=T\triangle\{i\}\triangle\{l\}$。在联合律下置
$$
          U=\frac{W_T}{P_T},\qquad
          V=\frac{P_T W_{T'}}{a_S a_{S'}} .
$$
零分母不入样。两量均非负。第一次用单根磁腿，第二次保留三根，得到
$$
 \begin{aligned}
      \lim_R\mathbb E_* U &=G(x,f),\\
      \mathbb E_*[V\mid T]&=(L^2W)_T/P_T,\qquad
      \lim_R\mathbb E_*\!\left[\mathbb E_*[V\mid T]^2\right]
                        =3h+12G(x,f)^2\le15h.
 \end{aligned}                                                      \tag{3}
$$
条件中的 $T$ 包括横向真值。末式只需 $\|L^2 W\|_2^2$，即两侧点磁腿加零层四枚同轴磁腿。零层碰撞用普通配对及 $\rho<2$，点磁腿相互及与面有正距。按 Wick 计，若两点彼此相接有三项，若都接面则有十二项。

以下证明任一联合分布聚点满足
$$
       \boxed{\quad
            (\sqrt{q_S}-\sqrt{q_{S'}})^2
                    \le (m_S-m_{S'})^2+4 U V .
             \quad}                                                \tag{4}
$$
此处 $U,V$ 仍指聚点中的两个非负量。除 (2) 外，传递所需的奇向量误差只用以下两式。对任意奇向量 $E$，
$$
 \begin{aligned}
       \mathbb E_*\frac{|E_T|^2}{P_T^2}
              &=\|E\|_2^2/g,\\
       \mathbb E_*\frac{P_T |E_{T'}|}{a_S a_{S'}}
              &=g^{-1}\langle L^2 P,|E|\rangle
                    \le g^{-1}\|L^3a\|_2\|E\|_2 .
 \end{aligned}                                                      \tag{5}
$$
确实联合密度恰为 $w_i w_l a_S a_{S'}/g$。第二式先消去两个偶向量，再对两次翻转求和。这一处理允许单个 $w_i$ 很小，或 $a_{S'}/a_S$ 很大。

## 自适应的两相

令 $z=s^e+\mathrm i s^j,\ B=z^2/b_R,\ Z=z/\sqrt{g_R}$。取距 $x$ 为 $\eta>0$ 的互异正侧卫星 $x_b$，定义关于实变量 $v$ 的半侧读数
$$
             H(v)= B(x)\prod_{b=1}^n
                \left(1+\frac{\mathrm i v\overline{Z(x_b)}}
                                      {\sqrt2\,nG(\eta)}\right).
$$
给定联合记录，在偶指标 $S$ 上再插入
$(1+\mathrm i s\sigma_i)(1+\mathrm i t\sigma_l)$，$s,t$ 为任意实数。由[单轴实锥](../fock/walsh.md#每个偶指标上的实根性)和[两个相位](../fock/phase.md#保留两个相位)，所得多项式为实根或零。这里零层的纵向符号在已知横向数据下就是纵向坐标除以正振幅，两因子可分别作一次截取。即使 $i=l$ 也可使用两个标签。可先对所有有理参数同时使用，再由实根闭合允许参数依赖整份记录。

给定 $u>0$、实 $\gamma\ne0$，取
$$
                 s=\gamma a_S/P_T,\qquad
                 t=uP_T/(\gamma a_{S'}).
$$
除以 $a_S$ 后的实根式是
$$
 \frac{[H]_S}{a_S}-u\frac{[H]_{S'}}{a_{S'}}
             +\mathrm i\gamma\frac{[H]_T}{P_T}
             +\frac{\mathrm i u}{\gamma}
                         \frac{P_T[H]_{T'}}{a_S a_{S'}}.           \tag{6}
$$
先取格距极限，再送 $\eta\downarrow0$。逐固定 $n$、逐系数，可在 (6) 中用
$$
            B(x)+\sqrt2\,\mathrm i\alpha v Z(x)
                            -\tfrac\alpha2(1-1/n)v^2
$$
替代 $H(v)$。确实[单组卫星消去](../blocktilt/reservoir.md#只放一组卫星)的反射平方给**整份向量**的二阶误差趋零，未投到任一奇偶部分时正是原反射平方。对偶指标经 (2) 转成依概率误差，对奇指标用 (5)。单点 $B(x)$ 的向量二阶有界，因两端以反射正距分开。特别两个奇项中的常数系数都紧。

最后令 $n\to\infty$。实根或零在此步只用于已经降为至多二次的多项式。记
$$
       \tau=\frac{[\operatorname{Im} B(x)]_T}{P_T},\qquad
       \tau'=\frac{P_T[\operatorname{Im} B(x)]_{T'}}{a_S a_{S'}} .
$$
关于纵向反号，$\operatorname{Re}B,Y$ 为偶，$\operatorname{Im}B,X$ 为奇。因此在任一共同聚点，(6) 变成
$$
      d_S-u d_{S'}-\gamma\tau-u\tau'/\gamma
       -\alpha v(m_S-u m_{S'}+\gamma U+uV/\gamma)
       -\tfrac\alpha2(1-u)v^2 .
$$
将 $\gamma$ 和 $-\gamma$ 的判别式相加，除以 $2\alpha^2$，得到
$$
       (1-u)(q_S-u q_{S'})
                +u(m_S-m_{S'})^2+(\gamma U+uV/\gamma)^2\ge0 .
$$
先对有理 $u,\gamma$ 同时读，再用连续性。末项下确界为 $4uUV$。除以 $u$ 后对 $u>0$ 取下确界，就得 (4)。

## 由均值小转到均方误差小

由 (3) 和条件 Jensen，在取限以前就有
$$
  \mathbb E_* (UV)^{2/3}
      \le \mathbb E_*\left(U\,\mathbb E_*[V\mid T]\right)^{2/3}
      \le (\mathbb E_* U)^{2/3}
               \big(\mathbb E_*[\mathbb E_*[V\mid T]^2]\big)^{1/3}.
$$
故在任一聚点上，(4)、(1) 首行及下半连续性给出
$$
     \|\sqrt{q_S}-\sqrt{q_{S'}}\|_{4/3}
                          \le C\sqrt{h\delta}.
$$
另由 (2)，两平方根之和有全部固定阶矩界。用四阶和上式配对即给 (1) 次行。将 $4/3$ 阶界向上与任意高阶界插值，再乘平方根之和，得末行。例如先取 $p>2$ 很接近二，再取 $M$ 足够大，插值权重
$(1/p-1/M)/(3/4-1/M)$ 大于 $2/3-\epsilon$ 即可。所有待估绝对矩在取限前由 (2) 一致可积，故各聚点上界给出 (1)。

若 $f$ 为[同胞面端](../frame/face.md#按两个同胞面端抽样)中边长 $r$ 的方片，归一前 $G(x,f)\lesssim_x r^2$ 且 $G(f,f)\gtrsim r\Phi(r)$。此时归一后的 $\delta\lesssim_x r^{3/2}/\sqrt{\Phi(r)}\to0$，最后一步可用 $\Phi(r)\gtrsim r^2$。因此可同时按这些方片的面二点质量抽方片，(1) 给出恢复。这里只处理两次同胞翻转，尚未控制把整个面分成越来越多小胞后累计的误差。
