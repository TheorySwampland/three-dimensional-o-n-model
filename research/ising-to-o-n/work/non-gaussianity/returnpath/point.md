# 高根切口上一枚格点二荷与真实终点预报

**研究推导，待复核。** [一枚格点二荷的 Rayleigh 比较](../overlap/marker.md)在当前图无额外根时可以逐点再求和。只剩一枚正的额外根时，分别在两种符号的活动腿上读这一比较。下面证明，主桥的真实终点与末图另开桥的一次时间在原格点总变差下分开。另开桥的一访相对条件均值的变化只允许两种类型。

## 设置与记号

用[当前图的一访](../overlap/bilinear.md#终窗与时钟)的三维零场最近邻单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点及该温度的周期热力学极限，W、宽二荷纪录及磁链共同子列，先热力学后格距。磁窗非负光滑紧支，含 $R^{-3}/\sqrt{g_R}$，时间除以 $m_R=R^3 b_R$。主桥从 $w$ 到 $F$，$F$ 的初图方差规范到一，$w$ 的响应有正底。按任意真实停法停下，只计未读完的成功部分，报告 $\omega$ 可记下任意先前资料。用 $\mathbb E_\omega$ 表给定全部前缀后读完的条件平均。$q$ 为当前表，$p$ 为末图，$i$ 是活动点。$z=s^1+\mathrm i s^2$ 含实际半径，磁二点为 $V$。记
$$
   h=V_q(i,F),\quad L(b)=V_q(i,b)/h,\qquad
           d=(V_q(F,F)-1)_+ .
$$
只在 $d\ge\delta>0$ 时主张结论。取任意固定有限张 $[0,F]$ 内的光滑体窗，令 $a,b$ 等在它们及 $F$ 的实线性包中取值。$G$ 记初图磁二点的极限。置 $\chi_b=b_I/F_I$，$I$ 为主桥真实终点，$T_x$ 为主桥余段在 $x$ 的未定标停留。写
$$
 \begin{aligned}
    B_x(b,b)&=\tfrac12\langle z_x^2\bar z_b^2\rangle_q,&
    B^*_x(b,b)&=\tfrac12\langle z_x^2\bar z_b^2\rangle_p,\\
    C_x&=\mathbb E_\omega B^*_x,&
    m_x(b)&=\mathbb E_\omega[T_x\chi_b],\\
    A_x&=B_x-C_x,&
     U_x&=B_x(F,F)+C_x(F,F)+m_x(F).
 \end{aligned}
$$
二次式均按对称极化读两枚不同的磁窗。

## 结论

对每个固定定标紧区 $K$，
$$
       \boxed{\quad
         \frac1{m_R}\sum_{x/R\in K}
         \left|\mathbb E_\omega\big[(\chi_a-L(a))B^*_x(b,b)\big]\right|
                               \xrightarrow{\Pr}0 .
       \quad}                                                       \tag{1}
$$
因此在任意真实前缀处可先选格点位置的符号，再检验这个终端协差。它不要求 $b_R/g_R$ 有正底。

用 $U_x/m_R$ 计 $K$ 内的格点，$U_x=0$ 的位置略去。考虑 $(B_x,C_x,m_x)/U_x$ 以及 $L,d$ 的任一极限读数，省去 $x$ 和归一因子。具体可在 $\sum_K U_x/m_R$ 有界的部分取加权测度的联合聚点。则几乎处处
$$
 \boxed{\begin{aligned}
   &A(b,b)= B(b,b)-C(b,b)\le 2d L(b)m(b)
                         &&\text{对所有实 } b,\\
   &A(b,b)=2d L(b)m(b)
                         &&\text{若 } C(F,F)>0,\ \text{对所有实 } b .
 \end{aligned}}                                                      \tag{2}
$$
尤其第一行的半正定差只可集中在 $C(F,F)=0$ 的位置。这一点要先对每个格点施算子，不能用空间平均以后的二次源代替。

## 格点系数极限

由[一访夹逼](../overlap/heat.md#结论)、同文的末图公式及实际时间高矩，
$\sum_{x/R\in K}U_x/m_R$ 有界于概率意义。另有
$$
 \frac1{m_R}\sum_{x/R\in K}
        \mathbb E_\omega[T_x|\chi_b|\,|V_p(a,b)-G(a,b)|]
                                             \xrightarrow{\Pr}0 .   \tag{3}
$$
确实先对主桥全程用 Cauchy，一因子为紧区全部时间的二阶矩，另一因子用[末图的二点恢复](../arrival/linear.md#结论)。所有式子可在固定测试表的基上用，故加上它们的有限组合不会损失一致性。

以下在联合聚点中取定满足各极限的读数。用 $U_x$ 除 (3) 每处的期望，在所述加权测度下趋零，于是可以同时要求这份归一误差趋零。所有只依赖报告且以概率趋一的结论在总权有界的部分仍成立。写
$$
       u=L(a),\qquad v=L(b),\qquad E=e^{z_a+\bar z_b}.
$$
由[前缀的两种活动腿](../overlap/bilinear.md#两枚独立荷源)，在每个固定的磁源复紧集上有
$$
  e^{-G(a,b)}
     \left(\langle E\rangle_q,\,
            \langle z_i E\rangle_q/h,\,
            \langle\bar z_i E\rangle_q/h\right)
               \longrightarrow (1+d u v,\ v,\ u).
$$
在这些读数上各添一枚 $z_x^2/U_x$，则
$$
  e^{-G(a,b)}
     \left(
           \frac{\langle z_x^2 E\rangle_q}{U_x},\,
           \frac{\langle z_i z_x^2 E\rangle_q}{h U_x},\,
           \frac{\langle\bar z_i z_x^2 E\rangle_q}{h U_x}
     \right)
      \ \longrightarrow\
          \left(B(b,b)+D(a;b^3),\
                         H(b;b,b),\
                         2m(b)+H(a;b,b)\right).                     \tag{4}
$$
其中 $H(a;b,b)$ 是 $\mathbb E_\omega[\chi_a B^*_x(b,b)]/U_x$ 的聚点，$D$ 暂为待定的双次数 $(1,3)$ 多项式。

说明 (4) 的交错。对 $a,b$ 先取非负，在复参数 $\xi$ 上以 $\xi a,\xi b$ 同时放大。按[格点二荷的次数证明](../overlap/marker.md#一枚二荷至多留下三项)，插入一枚正荷或负荷，仅在原点阶数减一时才可能多出一枚非消失根。原配分去掉一根以后，余参数平方和趋零，一次和连同指数项趋于 $G(a,b)$。第一行不带活动腿时顺次添两枚正荷，原点阶数都只增加，故至多留下原有的一枚根。第二行先放 $z_i$，这时已经没有额外根，再插两枚正荷，仍然没有。第三行先放 $\bar z_i$，也没有额外根，随后两次插入原点阶数先减后增，故至多留一枚。

具体在正窗上可先用 $a,b$ 均支配 $F$ 的一个小正倍数，再以连续性处理零值。若应有最低项为零，先在固定有限图加任意小的正窗及正耦合，固定各归一数，令扰动对所有读数的误差趋零即可。每一行除去原点幂后只需其前两项有界，就能用根乘积在复紧集控制整行，理由是删去最后允许的一枚大根以后，其余最上面一根也趋零，其余根的一次和仍趋于规定值。若原点幂的系数趋零，保留它乘最大根参数即可，不要求最大参数本身有界。用正磁矩系数把尾项放大至 $F$ 的固定倍数，再由荷平衡及解析唯一性恢复两组变量。

要看上述低阶项，第一行在 $a=b=F$ 的首项是 $B_x(F,F)/U_x$，下一项至多再乘 $V_q(F,F)$，由[固定负源以后的同向抽腿](../reconnect/pin.md#钉点后的同号源)。第二行最低项恰是 $H(b;b,b)$ 的有限图量，由活动腿接一根 $b$ 即得，这一行无根，故仅需最低项。第三行的完整未去指数表达式为
$$
      \frac1{U_x}\mathbb E_\omega
        \big[\chi_a\langle z_x^2 E\rangle_p+
                             2T_x\chi_b\langle E\rangle_p\big].
$$
事实上反号活动腿或接到磁窗 $a$，或切在 $x$ 而用掉两枚正腿，见[实时间切口 (2)](../overlap/heat.md#有限图的两种活动腿)。所以最低项为 $2m(b)$，再去掉共同指数后的下一项就是 $H(a;b,b)$，用到了 (3)。这些项都按 $U_x$ 计有界，证得 (4)。

## 先分开真实终点

对每个 $\lambda\ge0$，在原图乘 $1+\lambda z_x^2/U_x$。由[一枚二荷下的实稳定性](../overlap/marker.md#两份-rayleigh-约束)，把每根源旋到纯虚方向时有实稳定逼近。确实在额外的 $\mathrm i p z_x$ 源上这是
$1-(\lambda/U_x)\partial_p^2$，可分成两个实一阶因子。随后可加活动腿变量或其它磁源做 Rayleigh 比较。

以 $\mathrm i a,\mathrm i b$ 代入，$a,b$ 实，去掉共同指数后记
$$
 \begin{aligned}
     P&=1-d u v-\lambda B(b,b)+\lambda D(a;b^3),\\
     Y_+&=v-\lambda H(b;b,b),\\
     Y_-&=u+2\lambda m(b)-\lambda H(a;b,b).
 \end{aligned}
$$
两种活动源的偏导各为 $-Y_\pm$，这里还除过 $h$。对任一非负方向 $g$，正磁源 $a$ 沿 $g$ 的偏导记为 $\partial_g$。实稳定的两变量 Rayleigh 不等式给
$$
                P\partial_g Y_\pm-Y_\pm \partial_g P\ge0 .
$$
取正号，因 $Y_+$ 与 $a$ 无关，
$$
            (v-\lambda H(b;b,b))
                   (d L(g)v-\lambda D(g;b^3))\ge0 .
$$
取 $b,g$ 均支配 $F$ 的某个正倍数，$H(b;b,b)\ge0$。且 $D(g;b^3)\ge0$，因为它是 (4) 第一行保留一枚根后的一次系数。两个常数项均正，所以两因子必成比例，即使有一处斜率为零也是如此。由多项式恒等，
$$
       D(a;b^3)=d u H(b;b,b),\qquad
              P=1-\lambda B(b,b)-d u Y_+ .
$$

取负号，$g=F$，让 $a$ 在整个实空间变化。两项都是 $a$ 的仿射式，其一次部分之差只能恒为零，即
$$
        dY_+\lambda\{uH(F;b,b)-H(a;b,b)\}=0 .
$$
因为 $d>0$ 且 $Y_+$ 不是零多项式，得
$$
                 H(a;b,b)=L(a)\,C(b,b),
$$
其中 $H(F;b,b)=C(b,b)$ 由定义。这先在所取的加权聚点中证明。对固定实窗，(1) 中的绝对误差除以 $U_x$ 有界，故固定总权截断后其加权均值趋零，放开截断即得 (1)。

## 反号活动腿给出一个等式

回到正、负两组磁源的实部都为正的区域，上面的乘子仍保留右半平面稳定性。对反号活动腿读对数导数，实部非负，先乘配分的模平方，再过极限。对任意实 $b$，将正源取 $F$，负源取 $\mathrm i b$，实部为零的坐标从内部逼近。由 (4) 和刚证的分解，去掉共同指数后，配分与反号插入分别为
$$
  1-\lambda B(b,b)+\mathrm i d v(1-\lambda C(b,b)),\qquad
        1-\lambda C(b,b)+2\mathrm i\lambda m(b).
$$
所以对每个 $\lambda\ge0$，
$$
   (1-\lambda C(b,b))
        \big[1-\lambda\{B(b,b)-2d L(b)m(b)\}\big]\ge0 .             \tag{5}
$$

若 $C(F,F)>0$，对 $F$ 的整个小开邻域都有 $C(b,b)>0$。两个因子只能在同一正位置换号，故
$B(b,b)-2d L(b)m(b)=C(b,b)$，再按二次多项式延拓到任意实 $b$。若 $C(F,F)=0$，由有限图各项配对非负和 $[0,F]$ 的支配，$C$ 在全部所取窗上恒零。此时 (5) 仍有 $B(b,b)\le2dL(b)m(b)$，得 (2)。

作为一个限制，若[一访的有号上界](../overlap/bilinear.md#终窗与时钟)对某个时钟 $v_0$ 未取等，则差只能由下列位置承担。按 $v_0(x/R)U_x/m_R$ 计，末图一访的条件均值 $C_x(F,F)$ 相对 $U_x$ 可任意小。这个限制还没有把这些位置从 $m_x$ 的后段时间中删去。
