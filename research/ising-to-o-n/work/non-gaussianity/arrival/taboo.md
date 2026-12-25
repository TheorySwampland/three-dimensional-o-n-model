# 每份混合核的逐点零值上界

**研究推导，待复核。** 延续[删去磁块后的高斯混合](mixture.md)的三维最近邻、$N=3$、偶周期磁化率端点、W、纯牛顿可积纪录。可在该页构造 $Q$ 时同时保证
$$
          \boxed{\qquad 0\le Q(x,y)\le G^{\mathbf c}(x,y)
                           \quad (dx\,dy\text{ 几乎处处}) .\qquad}    \tag{1}
$$
此式按取块后几乎每份样本成立。与[二次型上界 (6)](mixture.md#每一份核都满足零值条件)相比，这里还允许对两个不同的非负测试直接比较。关键是在未接入的经验表中保留整条路径，再把其中一条的后段换色。

## 经验表上的一次时间

先固定该页的 $f$，$G(f,f)=1$。在 $n$ 条普通桥和弱极限的同一实验中，给每枚经验端点对另附本条桥及定标占用 $L$，时间除以 $\alpha$。对正反两个方向作同样的平均。按[普通桥乘积律](../saturation/zero.md#牛顿平台)，固定 $n$ 的原桥极限是 $n$ 份独立参考桥。故按[经验测度的证明](mixture.md#未接入端点的经验测度)，先取格距极限、再送 $n\to\infty$，可保留一份随机正测度 $\mathcal Q_f$，满足
$$
        0\le\mathcal Q_f\le \mathcal B_{ff},\qquad
        (x,y)_*\mathcal Q_f=f(x)Q(x,y)f(y)\,dx\,dy .
$$
$\mathcal B_{ff}$ 是参考桥律，$(x,y)$ 读两端。该比较是逐样本的测度比较，因不加未接入限制的经验测度趋向确定的参考律，即使乘按门槛取块的总权也如此。

对固定非负光滑紧支窗 $v$，有条件上界
$$
    \mathbb E\left[\int L(v)\,d\mathcal Q_f
                              \ \middle|\ \mathbf c\right]
                   \le \int v(z)(G f)(z)(\bar Q f)(z)\,dz,\qquad
                    \bar Q=\mathbb E[Q\mid\mathbf c].              \tag{2}
$$
确实，取该页的非负块测试 $B$。在[未接入公式 (3)](mixture.md#在同一份余图上测试任意多条桥)中只取第一条路径作未接入限制，按 $v$ 取这条路径的一枚时间，端窗仍为 $f$。先把第一条路给 $X$，其它 $n-1$ 条全给 $Z$，留下 $Y$ 空轴。再在时间标记处将第一条路的后段[换成 $Y$](../replica/trace.md#在一次停留中途换色)。只改变后段上的振幅及边重数。$X$ 开边可耦合为只减，且所选的每一枚未接入块都原样保留，因为它们与整条第一路的访问点无交，内部也无任何改动。因此改色后只要求这些块在 $X$ 表上不含 $X$ 端点，按所有这样的块组求和，就给一个上界。这里无需 $B$ 关于块为递增函数。

令 $X_i,Y_i$ 为含 $\sqrt2$ 的实磁腿。换色上界正是
$$
        \frac1{(2n-3)!!}\ \mathbb E\sum_{\mathbf c}
                  B(\mathbf c)\,X_{\rm out}(f)\,Y(f)\,Z(f)^{2(n-1)}
                         \frac1{\alpha m_R}\sum_i v(i/R)X_iY_i .
$$
$X_{\rm out}(f)$ 限制一枚普通端在所选块组外，标记处的 $X_i$ 自然必须也在外，因为按块号平均后二者须在同一块。$Z$ 的编号固定配对只给分母中的配对数，$X,Y$ 各自只有两枚腿。

固定 $n$，用[异色真交的平方逼近](../reconnect/sign.md#两轴的独立符号)或[无余项的真张量](../frequency/residual.md#等式)把最后一个因子换成两根磁场的平滑乘积，按格距后去平滑。附加乘子的高阶矩由门槛及磁高矩控制。因[整张 $X$ 表和其它磁场独立](../skew/order.md#连实际磁场一起独立)，$Z$ 的磁矩消去分母，$Y$ 给出 $G f$。余下的 $X_{\rm out}$ 与 $X$ 配对，所选块号不贡献，按[混合律 (1)](mixture.md#结论)给 $\bar Q f$。于是得 (2) 乘 $B$ 的积分式，右侧不依赖先固定的 $n$。经验表中每枚编号同权，去掉时间截断可在左侧用非负下半连续性，故 (2) 成立。

## 用所选磁块作势

对几乎每份 $\mathbf c$，(2) 可对全体非负光滑紧支 $v$ 同时使用，由可数稠密窗和正包络即可。写
$$
        \mu=\sum_{j=1}^m \chi c_j,\qquad
                     v_l=\eta_l*\mu ,
$$
其中 $\chi$ 非负光滑且紧支在 $\{f>0\}$ 内，$\eta_l$ 为非负光滑紧支近似单位。$\mu$ 有有限牛顿能量。由[零值条件 (6)](mixture.md#每一份核都满足零值条件)，$\bar Q$ 消去 $\mu$。该论证在只读 $\{f>0\}$ 内的核时照用，因为 $v_l$ 最终都支在这个开集内。因此 (2) 右侧在 $v=v_l$ 时至多
$$
       \|G f\|_\infty\,\bar Q(f,v_l)\longrightarrow0 .
$$
这里用到了逐点 $\bar Q\ge0$，以及 $v_l$ 在牛顿能量范数中趋于 $\mu$。

对任意 $b>0$ 及光滑紧支 $0\le a,d\le C f$，因此
$$
 \begin{aligned}
   Q(a,d)
       &\le\int \frac{a(x)d(y)}{f(x)f(y)}
                        e^{-b L(v_l)}\,d\mathcal B_{ff}
                          +C^2 b\int L(v_l)\,d\mathcal Q_f\\
       &=\left\langle a,(\mathcal L+b v_l)^{-1} d\right\rangle
                          +C^2 b\int L(v_l)\,d\mathcal Q_f ,
             \qquad \mathcal L=G^{-1}=-\Delta/(4\pi) .
 \end{aligned}                                                       \tag{3}
$$
零分母处取零。第一步用 $1-e^{-x}\le x$，第二步用[参考桥的时间公式](../plateau/fraction.md#连续场上的三个根)。给定 $\mathbf c$，误差在条件均值中趋零。第一项已不含 $\mathcal Q_f$ 的抽样，故 (3) 在取极限以后给 $Q$ **逐样本**的上界。

## 正势趋向指定零值

记 $u_l=(\mathcal L+b v_l)^{-1}d$。在能量内积 $\langle u,w\rangle_{\mathcal E}=(4\pi)^{-1}\int\nabla u\cdot\nabla w$ 中，解满足
$$
          \langle u_l,\phi\rangle_{\mathcal E}
                     +b\int u_l\phi\,v_l=\int d(z)\phi(z)\,dz .
$$
有 $0\le u_l\le Gd$，能量范数一致有界。取弱极限 $u_b$。对固定光滑紧支 $\phi$，$\phi v_l$ 在牛顿能量中趋于 $\phi\mu$，因与 $\eta_l*(\phi\mu)$ 的差由 $C_\phi l\,v_l$ 支配。因此
$$
            \langle u_b,\phi\rangle_{\mathcal E}
                       + b\int u_b\phi\,d\mu=\int d(z)\phi(z)\,dz .
$$
有限能量的正测度给出连续映射 $\dot H^1\to L^1(\mu)$，由对 $|\phi|$ 用能量 Cauchy 即得。故 $0\le u_b\le Gd$ 也按 $\mu$ 几乎处处成立。又 $u_b$ 有界，故最后的等式可延拓至全部能量测试，取差即可得唯一性。

再取 $b\to\infty$。以 $u_b$ 自测知 $\int u_b^2\,d\mu=O(1/b)$，弱极限在 $\mu$ 上为零。在同样为零的能量测试上保留原方程，故该极限是 $Gd$ 到零值子空间的投影。最后令 $\chi$ 的正集递增穷竭空间，并在每一步使用正集够大的 $f$。这些闭子空间递减，投影收敛到 $G^{\mathbf c}d$，由[零值核的定义](../replica/obstacle.md#零值约束传至整条路径)即得。

在[混合核的全空间取限](mixture.md#未接入端点的经验测度)中，上述不等式可先固定 $\chi,a,d$。对每个够大的 $f$，右端只依赖 $\mathbf c,a,d,\chi$，且由 $G(a,d)$ 上控。关于 $\mathbf c$ 的可测性即可，因为所选块的边缘在整个序列中相同。具体将右端当作有界可测的块函数，用有界连续函数在该固定边缘下作一次平均逼近，即可把差的正部积分传给共同弱极限。再取可数递增的截断和可数稠密的非负窗对，就得到 (1)。

此证明只给上界。没有证明路径一旦避开这些指定零值便一定在未接入的经验测度中保留。
