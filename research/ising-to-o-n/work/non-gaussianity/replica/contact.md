# 同图的真接触极限恰是布朗交点局部时间的正倍数

**研究推导，待复核。** 取[四臂时间计算](fourtime.md)的三维最近邻、$N=3,4$、偶周期磁化率端点 $\beta_*$、W、磁盒和上指数二及所选回归子列。$G(\phi,\phi)=1$，$\phi\ge0$ 光滑，支在 $(8,9)^3$，$p=G*\phi$。在同一图上读两条指定的 $\phi\to\phi$ 体积窗普通桥，窗口取 $R^{-3}g_R^{-1/2}$ 单位。实际停留和 $T_i^1,T_i^2$ 未定标，整条路径及其占用 $L_1,L_2$ 按 $R^3 b_R$ 计时。$A$ 为原点周围充分小的闭立方体。取极限先送偶周期热力学体积，再送格距。

## 结论

在路径和下式左边的任何联合极限中，若[单点系数](fourprefix.md#相同的高荷单位)为 $a$，则几乎处处有
$$
       \boxed{\quad
       M_R=\frac1{R^3\sqrt{K_4(R)}}\sum_{i/R\in A}T_i^1T_i^2\delta_{i/R}
                \ \Longrightarrow\ 2a\,J|_A,\qquad a>0 .
            \quad}                                                  \tag{1}
$$
这里 $J$ 是两条独立极限布朗桥的交点局部时间，$\alpha=1/\sqrt2$。极限也可直接表述为 $M=2aJ|_A$。特别相同样本上的剩余方差为零。没有对比例 $2a$ 给出与 $b_R^2/\sqrt{K_4(R)}$ 的等式，故这一结论不抵触[原时间单位的严格损失](../symmetric/loss.md)。以下用 $\vartheta=2a$。

## 一处四荷读出总占用

位置变量 $x$ 限在 $A$。令 $D_S(w)$ 为[一枚时间](fourtime.md#在同一读数中加入一枚时间)的 $S=\operatorname{diag}(1,1,-2,0,\ldots)$ 张量。取 $\chi$ 为 $x$ 的光滑紧支测试，$w$ 是另一座小盒中的实光滑紧支测试，两个支撑间有一根坐标上的正间隙。记 $T(w)=L_1(w)+L_2(w)$。在格点，$h=0,1,2$ 时有
$$
 \begin{aligned}
  \frac1{24R^3}\sum_i \chi(i/R)
          \left\langle Q_{i/R}(u)\bar z_F^4 D_S(w)^h\right\rangle
       =\int M_R(\chi)
             \big\langle(T(w)+D_S^q(w))^h\big\rangle_q\,d\Pi_2 .
 \end{aligned}                                                       \tag{2}
$$
$u=(e_1+\mathrm i e_2)/\sqrt2$，$q$ 是两条桥扣完后的公共余图，$D_S^q$ 使用实际余半径。确实 $S$ 在复平面上为单位矩阵，所有经过标记的线仍从四荷出发到四枚普通反端，余下的标记在余图中读。四根线的任一双射配法相同，按[真实时间与矩阵标记](../paint/field.md#物理矩的表示)的切口计数即得。

由[余图的二次投影](../reconnect/spare.md#余图中的二次投影)，$\langle D_S^q(w)^2\rangle_q$ 在两桥律下趋于高斯真空无迹 Wick 张量的二阶矩，误差按任意固定次范数趋零。具体地，先对一个两色平方差用该页最后的 $v_q$ 收敛及高矩，再由余图的旋转不变性给一般无迹矩阵。一次项精确为零。[接触幂尾](armtail.md#结论)允许带 $M_R(\chi)$ 使用此收敛。

另一方面，对 (2) 左边使用[单点四荷及真实张量](quarticpole.md#平滑磁窗轴向极限和一枚时间)。如果 $w$ 中心在 $x$ 的一根坐标的高侧，就可单独隔开 $x$；若在低侧，可把 $w$ 单独隔开，高荷与远窗在反射平方中另以横向坐标分开。这里后者只在 $w$ 也在 $A$ 邻域时使用。于是将四荷换成 $a$ 倍磁高斯的同号四次式，张量换成 $\alpha{:}\mathbf X^{\mathsf T}S\mathbf X{:}(w)/2$。无二次插入时密度是 $a p(x)^4$。在它上面，每条线按每枚有序标记插入 $\alpha G$，真空自成的两枚张量圈给出刚才的真空二阶矩。对照[交点取样的四臂分解](../paint/arm.md#参考测度与末端壳)，$J$ 的位置密度是 $\alpha^2 p(x)^4$。由此从两边消去真空项，得到
$$
    \boxed{\qquad \mathbb E M(\chi) T(w)^h
                   =\vartheta\,\mathbb E J(\chi) T(w)^h ,
                                        \qquad h=0,1,2 .\qquad}     \tag{3}
$$
在 $h=1$ 时右边和左边都可按对称性改用 $L_1(w)$。该一次式也可撤去 $x$ 与 $w$ 的间隙。确实两份期望都给出位置和时间的局部有限正测度，先在分离小盒上极化，剩下的对角在每份样本上都没有质量，因为布朗路径的占用没有原子。二阶式只需保留分离条件。

## 由与一条旧桥的共同接触分开两份占用

在任意固定的 $l+1$ 条同窗桥的联合极限上写
$$
              Z_1(\chi)=\alpha\int_A\chi(x)p(x)^2\, L_1(dx).
$$
对布朗桥，$Z_1=\mathbb E[J_{12}\mid\gamma_1]$，由另一条桥的一次密度及[交点局部时间的二阶逼近](../paint/measure.md#交点局部时间)得到。现在有
$$
 \begin{aligned}
   \mathbb E M_{12}(\chi)M_{13}(\chi)
       &=\vartheta^2\,\mathbb E Z_1(\chi)^2,\\
   \mathbb E M_{12}(\chi)Z_1(\chi)
       &=\vartheta\,\mathbb E Z_1(\chi)^2 .
 \end{aligned}                                                       \tag{4}
$$
第一式是[两枚接触共享一条桥的密度](fourtime.md#结论)，因为布朗桥的二阶占用核为 $2\alpha^2p(x)G(x-y)p(y)$。第二式是 (3) 的单臂一次式。追加固定条数的桥不改变原来边缘，见[接触矩](armtail.md#结论)。可以对每个 $l$ 在原来两桥的聚点上再取一个更小子列。

由交换性及 (4)，
$$
      \mathbb E\left|\frac1l\sum_{j=2}^{l+1}M_{1j}(\chi)
                                  -\vartheta Z_1(\chi)\right|^2
          =\frac1l\left[
              \mathbb E M_{12}(\chi)^2
                              -\vartheta^2\mathbb E Z_1(\chi)^2\right].
$$
给定第一条桥的条件期望与 $l$ 无关，故送 $l\to\infty$ 得
$$
              \mathbb E[M_{12}(\chi)\mid\gamma_1]
                                 =\vartheta Z_1(\chi) .
$$
第二条桥同理。在 (3) 的二阶总占用平方中减去这两份单桥平方，便有
$$
        \mathbb E M(\chi) L_1(w)L_2(w)
                      =\vartheta\,\mathbb E J(\chi)L_1(w)L_2(w)
                                                                    \tag{5}
$$
在分离小盒上成立。

## 方差

在 (5) 对 $w$ 取以 $y$ 为中心的同一平滑近似单位，并对 $y$ 作紧支位置积分。只要 $y$ 和 $\chi$ 的小盒有正间隙，便可先固定平滑宽度再令它趋零。两份占用平滑后的乘积以二阶范数趋向 $J$，由[布朗二阶密度的平方可积性](../paint/measure.md#交点局部时间)即可。因而
$$
               \mathbb E M(dx)J(dy)
                            =\vartheta\,\mathbb E J(dx)J(dy)
$$
在 $A^2$ 成立；两份都没有对角质量，因为 $J$ 没有原子。再用[同一对接触的密度](fourtime.md#结论)得
$$
               \mathbb E M(dx)M(dy)
                            =\vartheta^2\,\mathbb E J(dx)J(dy).
$$
确实两桥独立时交点测度的二阶核为 $4\alpha^4 p(x)^2G(x-y)^2p(y)^2$。按任意实光滑 $\chi$ 积分，两等式给 $\mathbb E(M(\chi)-\vartheta J(\chi))^2=0$。以可数稠密测试取共同满测集得到 (1)。
