# 单边二荷源下的逐腿交错和零点分配

**有限图推导，待复核。** 用[不同场路](shear.md)的单边二荷源
$$
       V=\sum_{e=xy} J_e a_e z_x z_y+\sum_x w_x z_x^2,\qquad
                         a_e,w_x\ge0 .
$$
在任意整数背景 $P$ 下，正、负腿的相邻比沿剂量走相反方向。以下还给出每个负零点在所有外场位置的总分配，不需要假定零点单重。

## 相邻比的正测度

取有限连通 XY 图，$h\ge0$ 不恒为零，$P$ 各符号标签可重合。记
$$
   F_P(t)=\frac{\langle Z_P e^{tV}\rangle_h}{\langle Z_P\rangle_h},
   \qquad m_x^\pm(t)=
       \frac{\langle Z_P z_x^{\pm1}e^{tV}\rangle_h}
            {\langle Z_P e^{tV}\rangle_h},\qquad
      \mathcal N_P(t)=t F'_P(t)/F_P(t).
$$
这里 $Z_P$ 是原半径的磁词，分母在 $t\ge0$ 上严格正。$F_P$ 仍有[负零点乘积](shear.md#为什么只有负零点)。以 $\Lambda_P$ 记不重的正倒根，即 $F_P(-1/\lambda)=0$，$n(\lambda)$ 为重数。对 $t\ge0$，
$$
 \boxed{\begin{aligned}
       m_x^+(t)&=\sum_{\lambda\in\Lambda_P\cup\{0\}}
                                      \frac{A_{x\lambda}}{1+\lambda t},\\
       m_x^-(t)&=m_x^-(0)+\sum_{\lambda\in\Lambda_P\cup\{0\}}
                                      \frac{t B_{x\lambda}}{1+\lambda t}.
 \end{aligned}}                                                     \tag{1}
$$
两套系数都非负，分别求和为 $m_x^+(0)$ 和 $(m_x^-)'(0)$。

证明时把普通正、负源分别记作 $s_i z_i+r_i\bar z_i$，只在最后赋值。按[右半平面稳定逼近](../../../ising-to-o-n/work/lee/response.md#单点谱表示)和[单边二荷的热算子](shear.md#为什么只有负零点)，在剂量一的配分上作 $P$ 所给的各次偏导，仍保留稳定性。将 $t=u^2$、$\Re u>0$，按总荷平衡把 $z_i$ 替换为 $z_i/u$。除去背景总荷 $q$ 所给的 $u^{-q}$，现在正负源为 $h_i/(2u),h_i u/2$。所以 $F_P$ 的零点只可能落在**严格负实轴**。增长阶的证明照旧，额外的 $|t|^{-q/3}$ 不改变上界。再作单次对数偏导，得到
$$
           u m_x^+(u^2),\qquad u^{-1}m_x^-(u^2)
$$
在右半平面实部非负。$h$ 有零点时先取正，再用 Hurwitz 与局部一致收敛。

给出部分分式的细节。在单点 Bessel 乘积有限截断中，上面两个函数都是奇实有理函数。仍可先令 $h>0$，在截断后再按连续性处理 $h_i=0$，只取 $P$ 的零剂量系数正的充分大截断。两者各有形状
$$
            c u+c_0/u+\sum_j c_j\,u/(1+\lambda_j u^2),
                       \qquad c,c_0,c_j\ge0 .
$$
这由右半平面实部的符号在每个极点及无穷远处给出，见[同类部分分式](../../../ising-to-o-n/work/non-gaussianity/radiallaw/charge.md#任意标号同时换表)。正腿的 $c_0$ 为零，负腿的 $c_0=m_x^-(0)$。截断多项式 $F_P$ 的一阶系数控制全部倒根，因此对应测度有统一紧支撑；总重由原点的系数确定。取极限后，正坐标的支撑由紧集上的零点收敛确定，聚到零处的量可并入 $c$。逐项系数收敛及总质量有界，得到 (1)。

## 每枚零点的预算

由总荷配平，
$$
      \sum_x h_x[m_x^-(t)-m_x^+(t)]
                         = 2q+4\mathcal N_P(t).
$$
因此 $h_x B_{x0}=0$，且
$$
       \boxed{\qquad
        \sum_x h_x(A_{x\lambda}+B_{x\lambda}/\lambda)
                        =4n(\lambda),\qquad\lambda\in\Lambda_P .
              \qquad}                                              \tag{2}
$$
事实上减去 $t=0$ 后各项非负，除以 $t$ 并送 $t\to\infty$，右边用 $\sum_\lambda n(\lambda)\lambda<\infty$ 及支配收敛得到零。再按各个极点取留数即得第二式。相反符号的差则给
$$
     \partial_{\log h_x}\log F_P(t)=
        \frac{h_x}2\sum_{\lambda\in\Lambda_P}
                \left(\frac{B_{x\lambda}}{\lambda}-A_{x\lambda}\right)
                               \frac{\lambda t}{1+\lambda t}.
$$
左侧在 $h_x=0$ 时作零。特别对任意简单倒根，
$$
       \sum_x|\partial_{\log h_x}\log\lambda|\le 2 .                \tag{3}
$$
重根可将对数改为其小邻域内全部倒根对数之和，右侧乘重数。这里对每个孤立零点团用小圆周上的对数导数积分或局部因式分解，团内对数之和对参数可微；固定参数处的留数给出上述导数。由 (2) 还可直接求和得到 $\sum_x|\partial_{\log h_x}\log F_P(t)|\le2\mathcal N_P(t)$。

## 追加腿与任意剂量

正腿只会降低活跃标记的对数导数，负腿只会提高。具体地，
$$
    \boxed{\qquad
      0\le\mathcal N_P(t)-\mathcal N_{P+x}(t)\le1,\qquad
      0\le\mathcal N_{P-x}(t)-\mathcal N_P(t)\le1 .
            \qquad}                                                \tag{4}
$$
这是因为两次差分别为 $-t(m_x^+)'/m_x^+$ 及 $t(m_x^-)'/m_x^-$，逐项用 (1)。消去共同零点后，相邻两表的零点交错。确实 (1) 的第一式在相邻实极点间递减，第二式递增，端点留数各有固定符号，非恒定时每个有界极点间隙均有且只有一个零点。对正表 $Q$，
$$
        \frac{\langle Z_{P+Q}e^{tV}\rangle_h}{\langle Z_P e^{tV}\rangle_h}
$$
还是 $t\ge0$ 上的完全单调函数，因为它是相邻正腿比的乘积。特别对任意另一个非负系数的单边二荷源 $W$，
$$
       t\longmapsto
       \frac{\langle Z_P W e^{tV}\rangle_h}{\langle Z_P e^{tV}\rangle_h}
$$
完全单调。此处剂量只沿通过零的射线变化。另加固定的单边二荷背景会改变变量代换，未在此使用。

在空背景上，由 (2)–(4)，[标准柱的单边检验](shear.md#标准柱的判据)在任意 $k$ 枚正腿后只需给 $\mathcal N_P$ 加 $k$。在一组分离边上同时用同一剂量时，也可按每个位置的正负相邻比读取总预算。没有由 (2) 单独得到倒根数的尺度一致上界。
