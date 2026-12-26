# 条件均值分解给出幂尺度的速度判据

**研究推导，待复核。** 用[整色割](kinetic.md)和[条件旋转速度](speed.md)，固定有限 $N\ge3$，$m_*=0$。这里直接对荷态使用一次分部，不先构造反对称原函数。可在外界固定后再把记录概率任意分组，允许少数组的 Poincaré 常数没有上界。

## 结论

固定边长 $l$ 的方形、外界 $\sigma$ 和时刻 $-1<t<0$。令 $p=p^\sigma$ 为条件记录概率，在 $n=Nl^2$ 个实坐标上写 $v(y)=Jy$。取一份可测的概率分解
$$
                      p=\int p_a\,d\lambda(a).
$$
允许随 $\sigma,t,l$ 改变。设在一组称为好的参数上 $C_P(p_a)\le l^B$，$B>0$ 固定。记
$$
       D_l=\sup_{-1<t<0} l^{-2}\,\mathbb E_\sigma\left[
             \int_{\rm 好} T(p_a)\,d\lambda(a)
               +\int_{\rm 其余}\int |v|^2dp_a\,d\lambda(a)\right].
$$
这里 $T(p_a)$ 为[旋转速度平方](speed.md#结论)，用普通梯度；未要求各个 $p_a$ 都是正态混合。外界按零场平移不变态取。对任意这样的分解，有固定 $c_0,\epsilon>0$，对固定 $0<c\le c_0$ 及 $l=\lfloor\mu^{-c}\rfloor$，
$$
        \boxed{\qquad g(\mu)/\mu^2\lesssim D_l+\mu^\epsilon .
                          \qquad}                                    \tag{1}
$$
特别地，若不分组，除概率 $O(l^{-\delta})$ 的外界外其余都有 $C_P(p^\sigma)\le C l^{1-\delta}$，$0<\delta<1$，坏外界概率关于 $t$ 一致，则 $g(\mu)=O(\mu^{2+\epsilon'})$，$\epsilon'>0$。确实在好外界上用[得分上界 (3)](speed.md#角度得分)得 $T(p^\sigma)\lesssim l^{2-\delta}\log(2l)$，其余直接用 $\int |v|^2dp^\sigma\lesssim l^2$。

## 只控制本盒梯度的两个项

给定盒外一步真自旋及其它方形的记录，盒中整色割仍服从 $p$。令 $f$ 为真实归一化荷态 $u_t$ 作为本盒记录的函数。固定截面下它和一阶导数有界，允许在一般组测度下通过大球截断使用速度定义。置
$$
       \omega=\operatorname{Im}(\bar f\nabla f),\qquad
                          d_a=\int|\nabla f|^2dp_a.
$$
先用空间上的球截断修饰 $v$。取固定充分大的 $H$，$v_*=v\mathbf1_{\{|y|\le H l\}}$，记 $T_*(p_a)$ 为改用 $v_*$ 后的投影范数平方。在好组上将 $f$ 拆成组均值 $\bar f_a=\int fdp_a$ 与中心化部分，有
$$
 \left|\int v_*\cdot\omega\,dp_a\right|
             \le |\bar f_a|\sqrt{T_*(p_a)d_a}
                                    +H l^{1+B/2} d_a .               \tag{2}
$$
第一项用实泛函对复函数的同一范数界，第二项用 Poincaré 和 Cauchy。其余组只用
$$
        \left|\int v_*\cdot\omega\,dp_a\right|
                     \le\sqrt{d_a\int |v_*|^2 |f|^2 dp_a}.
$$
定义本盒上的有界非负函数 $Q(y,\sigma)$，它是在刚才分组选取的联合概率下，给定 $y$ 后对
$\mathbf1_{\rm 好} T_*(p_a)+\mathbf1_{\rm 其余}|v_*(y)|^2$
取条件均值。因此 $0\le Q\le H^2 l^2$。对 (2) 中的均值平方用 Jensen 后，前两式的合计给
$$
     \left|\int v_*\cdot\omega\,dp\right|
        \le H l^{1+B/2}\int|\nabla f|^2 dp+
             \sqrt{\int|\nabla f|^2dp\int Q|f|^2dp}.
$$
不用估计好坏两组的密度比。由 $T_*(p_a)\le 2T(p_a)+2\int|v-v_*|^2dp_a$ 及有界位移的正态尾，
$$
                 \mathbb E_\pi Q\le 2 l^2D_l+C e^{-c_1l^2}.          \tag{3}
$$

## 全层相加

在周期截面上取化学势 $\mu$ 的最优荷 $q$，$E_q\le\mu q\lesssim \mu^2 A$。按[整步梯度](kinetic.md#整步的梯度恒等式)取 $d_t\le E_q$ 的时刻，$\nu=|u_t|^2\mathbb P$。在 [$m$ 层耦合](local.md#在荷态下读一组固定的真自旋层)中取 $m=2l+4$。按[小熵](bias.md#一层的任意读数)，有某个固定 $\eta>0$ 使
$$
 \begin{aligned}
   &\limsup_{L\to\infty} A^{-1} D(\nu\Vert\mathbb P)
                                                   \lesssim\mu^\eta ,\\
   &\limsup_{L\to\infty} A^{-1}\sum_D\mathbb E_\nu Q_D
                       \lesssim D_l+e^{-c_1l^2}+l^3\mu^\eta .
 \end{aligned}
$$
取 $L$ 为 $2l$ 的倍数，每个 $D$ 上使用同一分解，幂可以减小到两行共用。第二行因每个资料位置至多进入有界个方形的测试，先用逐点耦合，再用固定盒真空的全变差收敛和 (3)。在真空中给出全部真自旋后各方形噪声独立且每点均值位移有固定上界，故对某固定 $c_2>0$ 有
$$
    \log\mathbb E_{\mathbb P}
        \exp\Big(c_2\sum_D |v(y_D)-v_*(y_D)|^2\Big)
                     \lesssim A e^{-c_1 l^2}.
$$
必要时缩小 $c_1$。以熵不等式可把 $v-v_*$ 的平方在 $\nu$ 下的每点均值上控为 $C(\mu^\eta+e^{-c_1l^2})$，仍取体积上极限。

因此逐盒加回截断外的读数并用 Cauchy，在 $x$ 为 $q/A$ 的任一聚点时，有
$$
      x\le H l^{1+B/2}\mu x+
            C\sqrt{\mu x\big(D_l+e^{-c_1l^2}+l^3\mu^\eta\big)} .
$$
取 $c_0$ 足够小即可吸收第一项，从而由 $g(\mu)\le \mu x$ 得 (1)。如需 $\epsilon$ 一致，只要先让 $3c_0<\eta/2$。这个估计用到每个好组对任意测试的 Poincaré 常数，仅是为了控制中心化的 $f$。若对本题的所有局部荷态有同一方差控制，则同样可用。还没有在真实条件记录上证明所需的速度下降。
