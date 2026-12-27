# 五至八分量只读各点投影长度时，转角方差比仍然无界

**研究推导，待复核。** 从[保留多个可见分量的转角极限](accumulate.md#多列的一步极限)出发。这次**所有中间读数**都只读同一张逐点长度表。主要困难是集体磁窗在可见块的平方不由这些长度直接给出，所以不能在各层随意加减该项。

## 结论

取 $5\le N\le8$ 及 $N-4\le m\le4$，固定 $m$ 维子空间 $P$，给定
$$
                      x_i=|\Pi_P s_i|^2 .
$$
令 $\mathcal D$ 为一根 $P$ 中的轴与一根 $P^\perp$ 中的轴之间的全图共同转角导数。则
$$
      \boxed{\qquad
          \sup_{\text{有限零场铁磁图},\,F\text{ 为 }x\text{ 的多项式}}
                    \frac{\operatorname{Var} F}{E(\mathcal D F)^2}
                             =\infty .
             \qquad}                                               \tag{1}
$$
图仍取[层次图](observer.md)，等权磁窗、传递性和 $N+\epsilon$ 的谱顶限制均可保留。特别 $(N,m)=(5,2),(6,2)$ 包括原问题的平面半径表。方差归一后，这些读数与其共同旋转平均之差在平方均值下趋零，因为各个跨块转角的能量都相同。$m=N-4$ 时直接给出四轴共同重采的低能量信号，见[共同转动](accumulate.md#主读数的能量可积)。

这里不能把[所有单调长度读数的余量](reveal.md)去掉单调性。本页没有约束多项式的度数和对数坐标梯度。因模拟块的投影长度不由块内各点的投影长度决定，也没有把本页的长度限制直接传给三维模拟图。

## 不再校正集体项的极限

记 $d=N-m$，$h=(N-4)/2$。对只读 $x$ 的中心化测试 $B$，沿用[可见与隐藏两类磁平方的协方差](accumulate.md#多列的一步极限)，
$$
        a_B=E[B Z_{m+1}^2]/\sqrt\Delta,\qquad
        j_B=E[B Z_1^2]/\sqrt\Delta,\quad
        c_B=E B^2,\quad e_B=E(\mathcal D B)^2 .
$$
这里取 $P$ 为前 $m$ 根轴，$Z$ 是旧图磁窗。用[真实临界窗提升](observer.md#一步后的条件负四阶)的 $M$ 份副本，记扣去新均值为 $\langle\,\cdot\,\rangle_0$。本页只使用
$$
                  S_B=\left\langle M^{-1/2}\sum_i B(x^{(i)})
                                                     \right\rangle_0 .
$$
按[联合极限 (3)](accumulate.md#多列的一步极限)，在 $M\to\infty$ 下，
$$
  \begin{aligned}
      S_B&\ \to\ G_B+
               \left\langle a_B |Y_{\rm hid}|^2+
                                   j_B |Y_{\rm vis}|^2\right\rangle_0,\\
      \mathcal D S_B&\ \to\
           B^\sharp+2(j_B-a_B)Y_1Y_{m+1}.
  \end{aligned}                                                     \tag{2}
$$
$G,B^\sharp,Y$ 三组独立，前两组中心高斯。$Y$ 的密度正比于 $e^{-T|Y|^2-|Y|^4/2}$。

置 $\epsilon=T^{-1},\ ds=\epsilon^2$，取有限批辅助读数 $D_l$。进行以下一步，
$$
             B'=(1-\gamma\,ds)S_B+
                     \epsilon\sum_l b_l\langle S_{D_l}^2\rangle_0 .
                                                                    \tag{3}
$$
允许 $B$ 也在辅助读数中。六点及八点项只在这次取极限时按 (2) 计算，不需要另加耦合。以 $C_{lt}=\operatorname{Cov}(D_l,D_t)$、$E_{lt}=E(\mathcal D D_l)(\mathcal D D_t)$ 记旧图交叉量。一步的四个变化等于 $ds$ 乘下列右端加 $o(ds)$，
$$
 \begin{aligned}
    \dot a_B&=-(h/2+\gamma)a_B+\tfrac m2(a_B-j_B)
                                              +2\sum_l b_l a_{D_l}^2,\\
    \dot j_B&=-(h/2+\gamma)j_B+\tfrac d2(j_B-a_B)
                                              +2\sum_l b_l j_{D_l}^2,\\
    \dot c_B&=-2\gamma c_B+\tfrac12(d a_B^2+m j_B^2)
                                          +2\sum_{l,t} b_l b_t C_{lt}^2,\\
    \dot e_B&=-2\gamma e_B+(a_B-j_B)^2
                                         +4\sum_{l,t} b_l b_t C_{lt}E_{lt}.
 \end{aligned}                                                     \tag{4}
$$

前两行的线性项既可用[有校正的式 (5)](accumulate.md#多列的一步极限)取 $\rho=j_B-a_B$，也可交换两块计算。平方项中，若 $Y$ 的一根轴为隐藏轴，
$$
   \operatorname{Cov}(S_{D_l}^2,Y_{m+1}^2)/\sqrt{\delta_N(T)}
               =2a_{D_l}^2\epsilon+o(\epsilon)
$$
在 (2) 的极限上理解，因为 $Y/\sqrt\epsilon$ 连同所有固定阶矩趋于协方差为 $I/2$ 的中心高斯，分子首项来自同一根轴的三个平方的三阶累积量 $\epsilon^3$。可见轴同理。方差及能量中，线性项与平方项的混合量在乘外面的 $\epsilon$ 以前是 $O(\epsilon^3)$，由 (2) 展开，高斯奇矩及中心化消去其余项。两份平方之间用高斯四阶矩，得到后两行的交叉量。

如下的连续极限使用全部读数间的协方差及导数协方差，可对 (4) 后两式极化，或直接在 (2) 展开。方程右端是这些有限个状态量的多项式，带有已定的时间系数。固定任意有限时段，知道了各对角量有界后，交叉量由 Cauchy 有界。确实先在局部解上按[有限段 Euler 逼近](quartic.md#连续极限及长段比值)从真实图传来协方差阵正半定性，再由这些上界延拓。下文给出全程所需的对角上界。

## 两份反向的辅助读数

先构造一份 $D$，希望 $a_D=1,\ j_D=-q$ 且 $q$ 很小。设 $1\le d\le4$，$1\le m\le4$，$d+m\ge5$。从一枚单位自旋及 $Z=s$ 起步，用中心化的 $(1-x)/d$ 作 $D$ 的正比例倍数，取倍数使 $a_D=1$。因 $E[Z_{m+1}^2\mid x]=(1-x)/d$，Beta 方差给
$$
                     q(0)=c_D(0)=d/m,\qquad e_D(0)<\infty .
$$
写 $c=c_D,\ e=e_D$。在 (3) 中只留一份辅助读数 $D$ 本身，取
$$
       \kappa=1-\sqrt{1-d/4},\qquad b=\kappa/c,\qquad
       \gamma=-h/2+m(1+q)/2+2b .
$$
以下先解确定的常微分方程，随后按时间表选用这些系数。由 (4) 有 $a_D\equiv1$ 和
$$
 \begin{aligned}
    \dot q&=(1+q)(d/2-m q/2-2\kappa q/c),\\
    \dot c&=(h-m-mq)c+m q^2/2,\\
    \dot e&=\big(h-m-mq-4\kappa(1-\kappa)/c\big)e+(1+q)^2 .
 \end{aligned}                                                     \tag{5}
$$
第二行用 $d/2-4\kappa+2\kappa^2=0$。

对 $d=4$，有 $q=c$，两者同解 $\dot c=-m c(1+c)/2$。对 $d\le3$，总有 $0\le q\le d/m$，并且 $c$ 在有限时段有正下界，因为 $\dot c\ge(h-m-d)c$。还可证明
$$
                      q\le L c
$$
取 $d=1,2$ 时 $L=3$，$d=3$ 时 $L=2$。在等号处，
$$
     \dot q-L\dot c=
        A+\big(A+(4-d)/2\big)q-\tfrac m2(L-1)q^2,\qquad
                            A=d/2-2\kappa L .
$$
$d=1$ 时 $m\ge4$，$A=3\sqrt3-11/2<-0.30$，该二次式至多 $-0.30+1.2^2/16<0$。$d=2$ 时 $m\ge3$，$A=3\sqrt2-5<-0.75$，同式至多 $-0.75+0.25^2/12<0$。$d=3$ 时 $A=-1/2$，一次项为零。故界成立。因此当 $d=1,2$ 时
$$
     \dot c/c\le h-m+m q/2\le (2d-m-4)/2<0.
$$
$d=3$ 时 $\dot c/c\le h-m<0$。三种情形下 $c,q$ 都指数趋零，$e$ 在 (5) 的第三行下一致有界。$d=4$ 时同样如此。

对原来的 $P$ 取上述 $D_1$。再将两块交换，取 $D_2$。两者都只读 $x$，交换后原输入改为 $1-x$。在同一列图上同一步骤同时构造，有
$$
       (a_{D_1},j_{D_1})=(1,-q_1),\qquad
       (a_{D_2},j_{D_2})=(-q_2,1),
       \quad
       c_{D_i}\le C e^{-\eta s},\quad e_{D_i}\le C .
$$

## 配平两块的能量

主读数 $F$ 从零出发，取 $\gamma=0$，在 (3) 中只用 $D_1,D_2$。等到 $q_1,q_2$ 均不超过 $1/2$ 并持续如此以后，取
$$
           b_1=\frac{h(1-q_2^2)}{4(1-q_1^2 q_2^2)},\qquad
           b_2=\frac{h(1-q_1^2)}{4(1-q_1^2 q_2^2)} ,
$$
此前都取零。这样从开动时刻起 (4) 的前两行都加上 $h/2$，故
$$
                 a_F=j_F\to1 .
$$
特别 $\dot e_F$ 中的 $(a_F-j_F)^2$ 精确为零。剩余项按 Cauchy 由 $C\sum_i c_{D_i}e_{D_i}$ 上盖，在全程可积。$\dot c_F$ 中的最后一项同样可积，故 $\dot c_F\to N/2$。各有限时段上的所有参数有界，分段光滑。由 (4) 的有限段逼近，每一段末端都可由真正的有限图和长度多项式任意逼近。再令终点增大，即得 (1)。
