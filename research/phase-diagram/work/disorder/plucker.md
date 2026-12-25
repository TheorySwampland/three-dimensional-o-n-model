# 边端相位下的两个外积与一列的转角

研究推导，待复核。用[每条边给一列](../inequality/incidence.md)的高斯表示。在四分量起的任意图上，同时扭转两个正交内平面，可以在同一组复高斯上各取一次混合外积。转角的二阶差得到一列一列的分解，单列的全部代价恰是该键上的同号二荷。这一等式对梯度扭转可推到三分量。

曲率差本身非负已有[逐轨迹比较 (3)](slice.md#两个转动的差)，二部图另有[两种扰相](../center/curvature.md)。本页关心的是曲率差的高斯列表示和其中不含跨列干涉的部分。

## 行表和投影

先在有限图的四分量上。指数中每条普通边 $e=ij$ 的强度为 $J_e\ge0$，每点有 $h_i X_i$，$h_i>0$。取 $\delta=2,\ \mathbb F=\mathbb C,\ \alpha=2$。每条边取一个重数 $k_e$，每点放 $d_i$ 行，记
$$
             t=\sum_e k_e,\qquad n=\sum_i d_i,\qquad r=n-t\ge0 .
$$
取 $n$ 行 $t$ 列的矩阵 $X$，这里矩阵与自旋坐标用下标区分。每份普通边副本给一列 $x_a$，只在其两端的行上放独立 $\mathbb F$ 高斯，第 $i$ 点每个实坐标方差为 $1/(\delta h_i)$。以该高斯测度乘
$$
   \frac1{\mathcal Z}
          \prod_e\frac{(J_e/2)^{k_e}}{k_e!}
          \prod_i\frac{h_i^{2d_i}}{d_i!(\alpha)_{d_i}}\,
             4^{-r}\det(X^*X)^2 .                                   \tag{1}
$$
对 $k,d$ 求和归一，$\mathcal Z$ 是原配分乘 $\exp(\sum_e J_e)$。空矩阵的行列式取一。该式在三分量仍使用同一约定，只将 $(\delta,\mathbb F,\alpha)$ 换成 $(4,\mathbb H,3/2)$，Hermite 行列式取 Moore 行列式。

按[固定重数 (1)](../inequality/incidence.md#每条边给一列)，取 $p_i=q_i=h_i/\sqrt2$。把该文的行按 $h_i^{-1/2}$ 缩放，两个行列式各提出 $\prod_i h_i^{d_i}$，余下的 $2^{-r}$ 合并源中的 $2^{-r}$ 就给出 (1)。几乎处处列满秩，记
$$
    G=(X^*X)^{-1},\qquad P=I-XG X^*,\qquad
    M_i=U^*E_i U,\qquad P=UU^* ,
$$
其中 $E_i$ 是第 $i$ 点的行投影，$U$ 为剩余 $r$ 维空间选标准正交基。则 $\sum M_i=I_r$。对 $\zeta_i=X_i+\mathrm i Y_i$，
$$
     \left\langle\exp\Big(\tfrac12\sum_i h_i
                     [(p_i-1)\zeta_i+(q_i-1)\bar\zeta_i]\Big)\right\rangle
               =\mathbb E\det M(p)\det M(q),\qquad
     M(p)=\sum_i p_i M_i .                                         \tag{2}
$$
由[核上的压缩 (3)](../inequality/frame.md#完全正协方差的多项式)直接读出。此处 $p,q$ 重新记为相对场的乘子。

## 两个平面的实角表

本节取四分量。为每条有向底边 $e=ij$ 指定角 $\theta_e,\phi_e$，反向时变号。分别在含场的 $X,Y$ 平面与空的 $Z,W$ 平面把边作用转过这两个角。记加过常数的配分为 $\mathcal Z(\theta,\phi)$，前式的 $\mathcal Z=\mathcal Z(0,0)$。设 $X_g$ 是对 $X$ 的第 $a$ 列，在参考方向的第一端各行都乘 $e^{\mathrm i g_e}$，第二端不动，余处为零。取
$$
            W_g=\mathop{\bigwedge}_{a=1}^t (X_g)_{\cdot a}.
$$
外积内积第一变量取共轭。用 $\int^\circ$ 表示 (1) 中去掉 $\mathcal Z^{-1}\det(X^*X)^2$ 的积分和求和。则有
$$
 \boxed{\qquad
    \mathcal Z(\theta,\phi)
       =\int^\circ
          (W_0,W_\theta)\,
                    \overline{(W_{-\phi},W_{\theta-\phi})}.
       \qquad}                                                     \tag{3}
$$
两列角表各自同时反号不改变配分，因为可在相应平面中作保留场轴的反射。

说明按普通重数和行表核对 (3) 的方法。把[关联矩阵 (1) 的实高斯](../inequality/incidence.md#证明)放在各条边上，仍只取每个边变量的一次系数，在第一端对这根实高斯作两平面转动。高斯积分还原的正是两端点积的旋转，两个自项仍给常数一。移入源后，原来的[部分置换](../inequality/frame.md#完全正协方差的多项式)中每条有向弧都带一个列标签，所用两行都是该列的端点行。弧在不同端之间时读一次带方向的相位，同端时读零角。开链只读 $\theta$，每个无源闭圈按两平面给
$$
                    \cos\Big(\sum\theta\Big)+
                    \cos\Big(\sum\phi\Big).
$$
这是把实高斯的四个分量配为两个标准复高斯后逐项 Wick 收缩的结果。开链的两个方向相加时也可用余弦；自环及相同格点上的行仍按标号区分。

右端先按 Cauchy–Binet 选两份行集，再在两个混合小行列式的乘积中配对。每列各有两个正向和两个共轭高斯元。标记一列时，两种收缩分别如下。

* 第一份内部自配、第二份内部自配，设两处行标为 $a,b$，则相位为 $e^{\mathrm i(\theta_a-\theta_b)}$，这里暂用 $\theta_a$ 表示该列在这一行的角。该列给[行列式配对](../inequality/frame.md#配对证明-2)的普通有向弧。
* 两份互配，第一份中被选行 $a$ 的正向元同第二份的共轭元配，第一份中行 $b$ 的共轭元同第二份的正向元配，则相位为 $e^{\mathrm i(\phi_a-\phi_b)}$。这些列形成两份共用的圈，因为在第一份中所有自配行都已有其唯一出入元。两份的排列符号在共用圈上一同消去。

即使四元都在相同行，也要算两种配对。于是每个闭圈独立取一类，在所有有向的部分置换上求和可反转每条圈，得到前述两份余弦。归一因子同 (1)，证明 (3)。这一步只用复高斯。

特别地
$$
  \mathcal Z(0,\phi)=\int^\circ \|W_0\|^2\|W_{-\phi}\|^2,\qquad
  \mathcal Z(\theta,0)=\int^\circ |(W_0,W_\theta)|^2 .
$$
不等式 $\mathcal Z(\theta,0)\le\mathcal Z(0,\theta)$ 逐样本成立。单独的配分比较也可直接按实配对，因四分量时一根闭路的迹非负。两个平面分别只用两轴，故以上物理图公式对 $N>4$ 可先固定四轴外的投影，条件边和点场分别换为 $J_{ij}r_i r_j,h_i r_i$，$r_i$ 为内四轴投影模，最后按真边缘平均。角配分的比值同样用原图边缘平均。

## 列之间的二次型

给一个实边表 $g$，记 $Q(g)$ 为含场平面与空平面的对数配分负二阶角导数之差。对一列 $a$，若 $e=ij$ 是其普通边，写 $v_a=E_i x_a$，令 $Y_g$ 的这一列为 $g_e v_a$。在四分量时有
$$
    \boxed{\quad
         Q(g)=2\mathbb E\operatorname{tr}
                            (G Y_g^* P Y_g) .
      \quad}                                                        \tag{4}
$$
反向扭转时换第一端与改变符号同时发生，因 $P x_a=0$，右侧不受影响。事实上对两份外积有
$$
    \|W_0\|^2\|W_{\epsilon g}\|^2-|(W_0,W_{\epsilon g})|^2
        =\epsilon^2\|W_0\|^2
               \|\Pi_{W_0^\perp}\partial_\epsilon W_{\epsilon g}|_0\|^2
                     +O_X(\epsilon^3).
$$
在同一个样本把原列右乘 $G^{1/2}$ 化成正交列，外积的一阶导数在旧列空间内的分量被投影去掉，剩下的项按被替换的列彼此正交。因而右侧二阶系数是 $\|W_0\|^4\operatorname{tr}(G Y_g^*P Y_g)$。两份角配分的一阶导数都为零。列不满秩的样本 $W_0=0$ 在此始终无贡献。每份固定重数及行表都可先取二阶系数；再求和时绝对收敛，因无相位配对总权乘 $C t^2\max_e |g_e|^2$ 即是上界。

在三分量时以下只对 $g_e=f_i-f_j$ 给出 (4)。写 $D_f=\sum_i f_i E_i$，此时 $P Y_g=P D_f X$，故 (4) 右端为
$$
          2\mathbb E\operatorname{tr}\big[M(f^2)-M(f)^2\big]
          =\sum_{i,j}\mathbb E\operatorname{tr}(M_i M_j)(f_i-f_j)^2 .
$$
由 (2) 在相对源为一处取两阶有 $\mathbb E\operatorname{tr}M_i M_j=h_i h_j\langle Y_iY_j\rangle/2$。这正是全局转角与[开图能量](../thermal/route.md#条件图与结论)给出的 $Q(g)$，空平面此时没有代价。

## 精确的一列代价

按每列单独取 (4) 中的对角项。上述三、四分量两种表示均有
$$
 \boxed{\quad
      2\mathbb E\sum_a g_{e(a)}^2 G_{aa}\|P v_a\|^2
            = \sum_{e=ij} J_e g_e^2
                       \langle X_i X_j-Y_iY_j\rangle .
       \quad}                                                       \tag{5}
$$
这是按**每份副本**取对角。若两份不同副本在同一普通边上，仍不计入左侧。

证明时选中一列 $x$，其余列为旧矩阵。用临时记号 $U,M_i$ 读旧矩阵的核压缩。置
$$
           w_i=U^*E_i x,\qquad w_j=U^*E_j x,\qquad w=w_i+w_j .
$$
两部分是独立高斯，协方差分别为 $M_i/h_i,M_j/h_j$。加上该列使列 Gram 行列式乘 $\|w\|^2$，新逆矩阵的相应对角元为 $\|w\|^{-2}$，新核是在旧核内压掉 $w$ 方向。故这一部分在权比中要积分
$$
      \|w\|^2\|w_i\|^2-|w^*w_i|^2
          =\|w_j\|^2\|w_i\|^2-|w_j^*w_i|^2.
$$
即使该列没有增加秩，右侧也为零。对高斯取期望得
$(\operatorname{tr}M_i\operatorname{tr}M_j
               -\operatorname{tr}(M_i M_j))/(h_i h_j)$。
在 (1) 上选列编号，阶乘消去，秩 $r$ 减一，故尚有 $2J_e$ 的倍率。最后由 (2) 的同侧混合导数，上述无分母的期望为
$h_i h_j\langle\zeta_i\zeta_j\rangle/4$，乘回 (5) 的二即得。一般 $N$ 可在三轴或四轴以外先固定，结论中的点积差按真边缘恢复即可。

## 列的对偶方向

定义
$$
     q_a=X G e_a/\sqrt{G_{aa}},\qquad
     B(f)=\mathbb E\sum_a \|P D_f q_a\|^2 .
$$
$q_a$ 是所选列相对于其它所有列的单位正交余量。由 $P D_f(I-P)=P Y_g G X^*$，作 Hilbert–Schmidt 内积再对列及样本用 Cauchy，(4)、(5) 给
$$
   \boxed{\quad
       Q(\nabla f)^2
          \le 2 B(f)\sum_{e=ij} J_e(f_i-f_j)^2
                                  \langle X_i X_j-Y_iY_j\rangle .
     \quad}                                                         \tag{6}
$$
确实取迹前，每列给 $(f_i-f_j)\sqrt{G_{aa}}$ 乘 $P v_a$ 与 $P D_f q_a$ 的实内积。

还有只用核矩阵的公式。令 $F=M(f)$、$N_e=M_i/h_i+M_j/h_j$，$\gamma=2/\delta$，则
$$
   \begin{aligned}
         B(f)&=2\sum_e J_e\mathbb E\,D(N_e,F),\\
         D(N,F)&=\operatorname{tr}N\operatorname{tr}(N F^2)
              -(\operatorname{tr}N F)^2
             +\gamma\big[\operatorname{tr}(N^2 F^2)-
                                         \operatorname{tr}(N F N F)\big].
   \end{aligned}                                                     \tag{7}
$$
同 (5) 删一列，新列贡献变为
$\|w\|^2 w^*F^2w-(w^* Fw)^2$。
用协方差 $N_e$ 的高斯二次型矩即得 (7)。在 $F$ 的特征基下，第二个方括号的值在零与前面两项之差之间，因为对 $N\succeq0$ 有 $|N_{ij}|^2\le N_{ii} N_{jj}$。

在齐次周期盒上，(6) 右侧末和至多为 $C M^2\sum_e(f_i-f_j)^2$，由[同号荷的二阶界](../anisotropy/harmonic.md#改变场强的两个界)。因而若能对低频 $f$ 控制 $B(f)\lesssim\sum_e(f_i-f_j)^2$，就能给[正场角响应 (3)](balance.md#角响应的幂与普通二点的幂)用到的 $D(h)\lesssim M$。当前只从定义有 $B(f)\le C |V|\|f\|_\infty^2$，因为边数的一次矩由真实键强控制。近零频率处尚缺两次波数的收益。
