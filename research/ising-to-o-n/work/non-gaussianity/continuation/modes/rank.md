# 双层极点的半正定余项与局部磁化

**研究推导，待复核。** 沿用[矩阵极限](../planes/pressure.md#假设与尺度)的 $N=3,4$、三维平方尾、$d\to0$ 以及 $K,v,\eta,Y,Y',M,M',W,U,D,T$。下文用 $\mathbb P_W$ 表示由 $e^W$ 归一化得到的概率。记 $V=\eta M,\ V'=\eta M'$。不假定精确全分量压力。

## 结论

给窗内各点赋位置 $x_i$，例如用窗边长除格坐标放在 $[0,1]^3$。记
$$
     \pi_R=\sum_i v_i^2\delta_{x_i},\qquad
     V_R(a)=\eta\sum_i v_i a(x_i)Y_i .
$$
沿 $\pi_R\Rightarrow\pi$、$(T,V,V')\Rightarrow(T,V,V)$ 的子列可再取子列。极限中能同时实现一份随机的 $\mathbb R^N$ 值密度 $m(x)$，使每个有限组确定性连续实测试有联合收敛
$$
 V_R(a)\ \Rightarrow\ \int a m\,d\pi,\qquad
 m(x)m(x)^{\mathsf T}\preceq T\quad(\pi\text{-几乎处处}).            \tag{1}
$$
同样可用给定的一组有限或可数个 $\pi$ 连续集的指标。特别 $V=\int m\,d\pi$，有逐样本的矩阵分解
$$
 \boxed{\quad
 T-VV^{\mathsf T}
   =\int (T-mm^{\mathsf T})\,d\pi+
     \int (m-V)(m-V)^{\mathsf T}\,d\pi\succeq0 .
 \quad}                                                           \tag{2}
$$
两项分别半正定。前批[极点稿 (9)](../planes/pressure.md#只需余迹在极点尺度下消失)只给出了二维投影的迹比较。这里的结论还保留每个分区上的一维比较。

有只依赖分量数的小常数 $\beta>0$ 以及与 $a$ 无关的 $C<\infty$，每个确定的 $a\ge0$、$\int a\,d\pi=1$ 都满足
$$
 \boxed{\qquad
      \mathbb E\left|\int a m\,d\pi\right|^{-\beta}\le C ,
      \qquad \mathbb E\int |m|^{-\beta}\,d\pi\le C .
 \qquad}                                                          \tag{3}
$$
这里的 $\beta$ 是负矩次数。特别，极限的额外高秩质量不能仅靠 $V=0$ 或在正比例的区域 $m=0$ 来实现。第二个结论涉及同一份随机密度，第一条不对随样本变化的权作断言。

## 把任意正收缩插进竖边

将 $Y$ 拼成空间乘颜色的实列向量。对确定的正自伴压缩 $0\preceq A\preceq I$，置 $T_A=\eta^2 Y^{\mathsf T} A Y'$，$A$ 可逐窗变化。则
$$
 \mathbb P_W(T_A<-s\eta^2)\le e^{-s}\quad(s\ge0),\qquad
 \mathbb E_W e^{c|T_A|}\le C .                                     \tag{4}
$$
确实在两副本独立律下，$\mathbb E e^{Y^{\mathsf T}B Y'}$ 的第 $n$ 项为相同矩张量在 $B^{\otimes n}$ 上的二次型除以 $n!$。若 $0\preceq B\preceq bI$，逐项至多为 $bI$ 的对应项。取 $B=I-A$ 得 $\mathbb E_W e^{-T_A/\eta^2}\le1$。再取 $B=I+c\eta^2 A$，用[极点的指数矩证明及正主项](../planes/pressure.md#矩阵极限)即得正向界。负向小指数矩由 Hölder 得到。这里不需要 $A$ 的矩阵元同号。

给任意空间单位向量 $w$ 和颜色单位向量 $e$，记 $S=\sum w_i e\cdot Y_i$，另一份为 $S'$。按[高斯观测](../planes/pressure.md#只需余迹在极点尺度下消失)给定 $H=Y+Y'+G$，其中 $G$ 是额外标准高斯。两层条件独立同分布，因此
$$
 0\le\mathbb E_W[(H_{w,e}/2-S)(H_{w,e}/2-S')]
    =\tfrac14(1-\mathbb E_W(S-S')^2).
$$
这里 $H_{w,e}=\sum w_i e\cdot H_i$。于是 $\eta(S-S')\to0$ 于均方，而 $\eta^2 SS'$ 由 (4) 紧，故 $\eta S$ 与 $\eta S'$ 同时紧且在联合极限中相等。取 $A=(I-ww^{\mathsf T})\otimes ee^{\mathsf T}$ 即给 $(e\cdot \lim\eta\sum w_iY_i)^2\le e^{\mathsf T}Te$，特别已得 $T-VV^{\mathsf T}\succeq0$。这里及下文的向量不等式可先在可数稠密方向上同时成立，再按连续性推广。

## 分区及极限密度

取一套递细的有限 Borel 分区，边界为 $\pi$ 零测集，最大直径趋零。可按坐标避开边缘分布的可数原子选网格。把所需的可数个连续集陆续加入分区。$B$ 是其中任一格，$p_R=\pi_R(B)$，$w_i=v_i\mathbf1_{\{x_i\in B\}}/\sqrt{p_R}$，在 $p_R>0$ 时取
$$
      A=(\operatorname{diag}\mathbf1_B-ww^{\mathsf T})\otimes ee^{\mathsf T}.
$$
由以上紧性和对角取子列得到各 $V_R(\mathbf1_B)$ 的联合极限 $Z(B)$，与 $T,V$ 一起取。由[空间权重 (1)](../planes/spatial.md#结论)，第一项对应的缩放读数趋于 $\pi(B)e^{\mathsf T}Te$。故由 (4) 得
$$
               Z(B)Z(B)^{\mathsf T}\preceq \pi(B)^2 T .
$$
$\pi(B)=0$ 时直接由 $\eta S$ 紧及 $\sqrt{p_R}\to0$ 得同一结论。对一般有界的格点系数 $\alpha_i$，同样先在 $\alpha_i\ne0$ 处选 $w_i$ 正比于 $v_i\alpha_i$，可见 $\eta\sum v_i\alpha_iY_i$ 随 $\max_i|\alpha_i|\to0$ 一致依概率趋零。因而从分区逼近连续窗没有额外误差。

$Z$ 在这些分区上几乎必然有限可加。在每级分区取 $Z(B)/\pi(B)$ 作为分段常值密度，零质量格填零。对每个这样的样本，在位置概率 $\pi$ 下它们构成由 $\sqrt{\operatorname{tr}T}$ 控制的有界向量鞅，故在位置上几乎处处以及均方收敛。取可测极限即得 (1)，展开平方得 (2)。

## 一个只用单轴零点的负矩界

这里先脱离双层。设 $X\in\mathbb R^N$ 各向同性，$N\ge3$，$\mathbb E(X^1)^2=1$，且
$$
 \phi(t)=\mathbb E e^{\mathrm i t X^1}
       =e^{-\gamma t^2}\prod_j(1-a_j t^2),
 \qquad a_j,\gamma\ge0,\quad \gamma+\sum_j a_j=1/2 .
$$
则存在只依赖 $N$ 的 $\beta>0,C_N<\infty$，使
$$
                          \mathbb E|X|^{-\beta}\le C_N.              \tag{5}
$$
任意分量的零场非负磁窗满足上述乘积，见[任意分量零点逼近](../../../continuity/cone-source.md#实铁磁图)及[单轴乘积 (3)](../../traceaxis/tilt.md#与普通源相同的交错)。这允许在有限或无限体积及任意非负竖耦合下应用。

**每个大频带必有小值。** 对足够大的 $L$ 有
$$
             \min_{\sqrt L\le t\le 2\sqrt L}|\phi(t)|\le L^{-1/200}.
                                                                    \tag{6}
$$
否则 $[L,4L]$ 内无平方零点，且
$$
 f(s)=-\log|\phi(\sqrt s)|=\gamma s-\sum_j\log|1-a_j s|,
 \qquad 0\le f(s)\le H=(\log L)/200 .
$$
逐项求导可由 $\sum a_j<\infty$ 得到。令 $n$ 为 $a_j>1/L$ 的项数，其余 $a_j<1/(4L)$。在 $[L,3L]$ 有 $f''(s)\ge n/(9L^2)$，取 $L,2L,3L$ 二阶差得 $n\le18H$。凸性又给 $f'(2L)\le H/L$，而前 $n$ 项每项的导数下界为 $-1/L$。故
$$
              \gamma+\sum_{\rm 其余}a_j\le(H+n)/L .
$$
大 $L$ 时前 $n$ 项的和至少 $1/4$，有某项 $a_j\ge1/(4n)$。在 $s=2L$ 它贡献至多 $-\log(L/(2n)-1)$，前 $n$ 项中的其余贡献非正。余下各项及 $\gamma s$ 合计至多 $4(H+n)$，用 $-\log(1-x)\le 2x$ 于 $x\le1/2$ 即得。于是 $f(2L)<0$，矛盾。

**球面平均。** $N\ge3$ 时均匀球面第一坐标在 $[-1,1]$ 的密度正比于 $(1-x^2)^{(N-3)/2}$，延零后有界变差。其特征函数 $\Omega_N(b)$ 在 $|b|\le1$ 至少为 $1/2$，在 $b\ne0$ 时模至多 $C_N/|b|$，后者由一次分部积分。令 $r>0$ 充分小，在 (6) 中取 $\sqrt L=1/(2r)$，选到的 $t$ 满足 $t r\le1$。写 $S=|X|$，由 $\phi(t)=\mathbb E\Omega_N(tS)$ 得
$$
          \mathbb P(S\le r)\le C_N r^{1/100}
                    +C_N r\,\mathbb E[S^{-1}\mathbf1_{\{S>r\}}].
$$
增大常数使之适用于 $0<r\le1$。两侧乘 $r^{-1-\beta}$ 在 $[\epsilon,1]$ 积分，$0<\beta<1/100$。令 $B_\epsilon=\mathbb E[(S\vee\epsilon)^{-\beta}\mathbf1_{\{S\le1\}}]$，左边为 $(B_\epsilon-\mathbb P(S\le1))/\beta$，右边至多
$$
              \frac{C_N}{1/100-\beta}
                 +\frac{C_N(1+B_\epsilon)}{1-\beta}.
$$
固定充分小的 $\beta$ 吸收后令 $\epsilon\downarrow0$，即证 (5)。

## 在双层极点上使用

先取分区上的非负简单函数 $a$，$\int a\,d\pi=1$。单分量方差需要正下界。为此将 $V_R(a)$ 插入[矩阵极限 (2) 的主项证明](../planes/pressure.md#矩阵极限)。在原先的 $e^U$ 加权下，该读数与 $V,V'$ 都趋于同一个 $u$。确实在辅助实场 $u/\eta$ 下，[实场逼近 (1)](../../../dimer-hit/transverse.md#实场定理)用于系数 $v_i a(x_i)$，给出均值预报项
$\sum_i v_i^2 a(x_i)u/\eta$，中心化的涨落紧。这里 $a$ 已固定，常数可依赖 $\|a\|_\infty$。该定理的场偏差有界条件由[极点稿的零点剖面](../planes/pressure.md#假设与尺度)对每个固定 $u$ 成立，$u=0$ 直接用零场二阶矩。乘 $\eta$ 后涨落消失，辅助积分中差模式权至多一。因此在以 $e^{W-U}\wedge L$ 截断、再令 $L\to\infty$ 的主项证明中，可以附上这些变量。对可数多个非负分区测试也可同时保留，先在任意有限维边缘验证正测度比较即可。

于是极限 $Z(a)=\int a m\,d\pi$ 的律至少含有以下正子测度
$$
             \frac{(2\pi)^{-N/2}}{\mu(1)} F(|u|^2)\,du
$$
（$\mu$ 用[极点稿 (2)](../planes/pressure.md#矩阵极限)的未归一单位）。因 $F(0)=1$ 且连续，这给 $\liminf_R\mathbb E_W(V_R(a)^1)^2$ 以统一正底，只需用有界截断测试。方差下界不依赖所选分区、简单函数或其上界。两层及新增耦合仍是一张零场铁磁图，故 (5) 给每个固定简单函数的极限负矩以同一上界，先归一化后用下半连续性即可。

一般非负 $a$ 用上述分区的条件均值逼近，积分仍为一。因 $m$ 在每个样本下本质有界，$Z(a)$ 随权在 $L^1(\pi)$ 收敛而逐样本收敛。Fatou 即给 (3) 第一式。再用 $a=\mathbf1_B/\pi(B)$，乘 $\pi(B)$ 后在同一级上求和，送级数趋于无穷，按鞅收敛和 Fatou 得第二式。

**剩余问题。** 在 $T=uu^{\mathsf T},m(x)=u$ 的预言主项上 (2) 的两项都为零。(1)–(3) 还不足以排除非零的半正定余项。例如只看这些限制，非零常向量密度仍可配更大的正定矩阵。要用[余迹判据](../planes/pressure.md#只需余迹在极点尺度下消失)，还需同时消去点态余项和位置间变化。即使消去，精确极点也仍是单层亏损趋零假设下的结论。
