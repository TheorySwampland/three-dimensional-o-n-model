# 真实端点的径向衰减在加噪投影中保留二阶范数

**研究推导，待复核。** 在[单自然盒](gap.md)的三维共形候选下，若两端之间有未读取的环，可以把无条件的径向展开送过内端的任意细弱报告。测试只用普通二阶范数，因而允许极稀有的高精度读数。关键是先在两份条件样本的指数重叠上作一次插值，把真实联合密度的平方可积余量保留到最后。这里只用有限的固定谱带、[标准柱曲率](../../os/vector/twist.md)以及 $1<2\Delta<3/2$。

## 设置

令 $X$ 为单位球内完整真磁场记录，$Z$ 为半径 $1/r$ 外的完整真磁场作归一化，$0<r<1/4$。各自真实律为 $\mu,\nu$。允许各端另有私有噪声。内端已有
$$
                 W=m(X)+\xi,\qquad \mathcal L(\xi)=\gamma ,
$$
$\gamma$ 是独立标准高斯。信号 $m$ 取任意精细的磁窗，直径至多 $C d$，上确界 $C d^{-3/2}$，每个 $d$ 球的重叠数有界，$0<d\le1$。强度系数固定。先令 $F$ 为 $X$ 的任意二阶测试，不读 $\xi$。后面允许来自更高精度报告、与 $W$ 共用部分噪声的测试。

则有 $\eta>0$、$C<\infty$，独立于 $d,r,F$，使
$$
 \boxed{\begin{aligned}
   \mathbb E[F\mid W,Z]-\mathbb E[F\mid W]
       &=r^\Delta\sum_{i=1}^2 b_i(Z)
                       \operatorname{Cov}(F,a_i(X)\mid W)
                           +\mathcal R,\\
       \|\mathcal R\|_2&\le C r^{\Delta+\eta}\|F\|_2 .
 \end{aligned}}                                                     \tag{1}
$$
$a_i,b_i$ 是最低磁层在内外两端的普通概率空间密度，见下文。特别是
$$
        \|\mathbb E[F\mid W,Z]-\mathbb E[F\mid W]\|_2
                            \le C r^\Delta\|F\|_2.                  \tag{2}
$$
此处测试在看到 $W$ 之前固定。若给定 $W$ 后才随意选择一枚高频测试，则 (2) 不是这种算子范数的估计。

## 真实边缘的平方可积核

由[全正时间的径向迹](../stress/volume.md#薄环与全正时间的迹)，真实联合律对 $\mu\otimes\nu$ 有非负密度 $K_r$。且
$$
      K_r=1+r^\Delta\sum_i a_i b_i+E_r,\qquad
                       \|E_r\|_{2,\mu\otimes\nu}\le C r^{\Delta+\eta_0}
                                                                    \tag{3}
$$
对某个 $\eta_0>0$ 成立。确实两端反射到单位球，普通二阶空间送入径向空间的映射为收缩。联合配对是在两个映射之间插入 $r^{D_{\rm rad}}$。因而球面谱正时间的 Hilbert–Schmidt 界直接给普通二阶空间的核，常数项与最低奇层由[磁层及余量](../stress/fusion.md)识别。对两端事件，核积分与实际联合概率相同，故为所述密度。余项用固定一段时间的迹和剩余时间的能隙。两个磁基正交归一，反演以后的外端取对偶基。

每个 $a_i,b_i$ 有全部有限阶矩。事实上给定 $p>2$，对任意一枚单位能量本征态 $v$（此处只指范数为一，能量为 $\lambda$），用[谱带准备](band.md#带任意精度的准备)的反射像逼近 $v$ 在内球的泛函。普通条件期望给一个 $L^2(\mu)$ 逼近，精度 $O(\delta^K)$，而第 $2p$ 阶范数 $O(\delta^{-\lambda})$。相邻二进 $\delta$ 的差在这两个指数之间插值，取 $K$ 大到使 $p$ 阶范数可和。极限的 $p$ 阶有限。另一端相同。

给 $z$ 记 $\mu_z=K_r(\cdot,z)\mu$。按[固定远端的指数重叠 (4)](../exit/pinning.md#送到一条子列的极限)，用 $d$ 作长度单位，每个固定 $A<\infty$ 有
$$
      \mathbb E_{\mu_z\otimes\mu_z} e^{A\langle m,m'\rangle}\le C_A
                                        \quad\text{对几乎所有 }z .   \tag{4}
$$
不加条件时同样成立，允许两份分别取 $\mu_z,\mu$，后者因指数内积核正定。特别 $h_z(y)=d\mathcal L(W\mid Z=z)/d\gamma$ 和无条件 $h(y)$ 对 $\gamma$ 的任意固定正负阶矩有共同上界。用全体外端磁场而非其有限坐标，可按[固定真外部](../exit/pinning.md)用条件投影传递。

## 在两副本之间插值

记 $k_m(y)=\exp(y\cdot m-|m|^2/2)$，对任意核 $L$ 写
$$
                 Q_L(F;z,y)=\int L(x,z)F(x) k_{m(x)}(y)\,d\mu(x).
$$
对每个固定 $p>2$，
$$
 \begin{aligned}
   \sup_z\|Q_1(F;z,\cdot)\|_{p,\gamma}
       +\sum_i\|Q_{a_i}(F;\cdot)\|_{p,\gamma}&\le C_p\|F\|_2,\\
   \|Q_{E_r}(F)\|_{L^2(\nu;L^p(\gamma))}
                         &\le C_p r^{\Delta+\eta}\|F\|_2.           \tag{5}
 \end{aligned}
$$
第一行的 $z$ 无实质作用。为证此式，将 $m$ 先放大为 $\sqrt b\,m$，$b\ge p-1$ 固定。放大版本的二阶范数控制原来的 $p$ 阶，因为 $T_{1/\sqrt b}k_{\sqrt b m}=k_m$。将放大后的密度平方在 $\gamma$ 上积分，得到两份独立样本和核 $\exp(b\langle m,m'\rangle)$。第一行立即由 (4)、$a_i$ 的固定高矩及对 $F F'$ 的 Cauchy 得到。

第二行记 $L=|E_r|$，$d\sigma=L(x,z)L(x',z)|F(x)F(x')|d\mu(x)d\mu(x')d\nu(z)$。所有被积函数可先用有界截断。上述二阶范数的平方至多为
$$
     \int e^{b\langle m,m'\rangle}d\sigma
       \le\left(\int d\sigma\right)^{1-\theta}
             \left(\int e^{(b/\theta)\langle m,m'\rangle}d\sigma\right)^\theta,
                                        \qquad 0<\theta<1 .         \tag{6}
$$
第一项在取幂前正是 $|E_r|$ 核作用于 $|F|$ 的二阶范数平方，至多 $C r^{2\Delta+2\eta_0}\|F\|_2^2$。此处取模不影响 Hilbert–Schmidt 范数。

第二项在取幂前至多 $C_{b,\theta}\|F\|_2^2$。在每个 $z$ 用
$L\le K_r+1+\sum_i|a_i b_i|$，这给非负内积核的若干份输入之和，交叉项由各自平方和支付。对 $K_r$ 的平方项，按 $\mu_z\otimes\mu_z$ 下的 Cauchy 及 (4) 上盖为 $C\int F^2 d\mu_z$，再积 $z$ 便只付普通二阶矩。常数项直接用 $\mu$，$|a_i b_i|$ 的平方项和第一行一样，再付 $\|b_i\|_2^2$。取 $\theta$ 使 $(1-\theta)(\Delta+\eta_0)>\Delta+\eta> \Delta$，得到 (5)。这里不要求 $K_r$ 在任何高于二阶的空间中可积。

## 撤回密度

令 $g(y)=\mathbb E[F\mid W=y]=Q_1(F;y)/h(y)$。按 (3)，
$$
 \begin{aligned}
    h_z(y)\big(\mathbb E[F\mid W=y,Z=z]-g(y)\big)
       &=r^\Delta h(y)\sum_i b_i(z) c_i(y) +R(z,y),\\
    c_i(y)&=\operatorname{Cov}(F,a_i\mid W=y),\\
    R&=Q_{E_r}(F)-g Q_{E_r}(1).
 \end{aligned}
$$
由 (4)、(5)，$g$ 与 $c_i$ 对 $\gamma$ 有所有需要的固定阶范数，至多 $C_p\|F\|_2$。余项 $R$ 的 $L^2(\nu;L^p(\gamma))$ 范数至多 $C_p r^{\Delta+\eta}\|F\|_2$。因实际联合律为 $h_z\,d\nu d\gamma$，除以 $h_z$ 以后在同一真实二阶范数仍有此界，只须按 $y$ 用固定高阶负矩。对主项，$\|h_z-h\|_{L^2(\nu;L^p(\gamma))}=O(r^\Delta)$，且其 $L^\infty(\nu;L^p(\gamma))$ 一致有界。插值到 $L^4(\nu;L^p(\gamma))$ 后乘 $b_i$，可将 $h/h_z$ 换为一，误差至多 $C r^{3\Delta/2}\|F\|_2$。略减 $\eta$ 即得 (1)、(2)。

## 高表的共同噪声

设高表的标准高斯噪声为 $\xi_0$，允许 $F=F(X,\xi_0)$，低表
$$
                 W=m(X)+D\xi_0+(I-D D^*)^{1/2}\xi
$$
其中 $D$ 是确定的严格收缩，$\xi$ 仍独立。若 $\|D\|$ 足够小且对每个所需的固定 $a$ 有
$$
                \mathbb E_{\mu_z}\exp(a|D^*m|^2)\le C_a             \tag{7}
$$
及其无条件版本，则 (1)、(2) 不变。一个例子是在半径 $R=1/d$ 的单位格盒读高表，在自然剂量 $t\asymp R^{-\beta}$、$\beta=3-2\Delta$ 下逐坐标降幅。$D$ 的各对角元至多 $C\sqrt t$，$m_i=\sqrt{t_i}\Phi(f_i)$ 用单位格窗。则 $|D^*m|^2\le C t^2\sum_i\Phi(f_i)^2$，且 $t^2 R^3\le C$，所以用[单窗任意平方指数](../exit/pinning.md#送到一条子列的极限)及 Jensen 即得 (7)。$d$ 足够小时 $\|D\|$ 满足所需条件。

说明修改。将 (5) 中 $F(x)k_m(y)$ 改为
$$
                k_m(y)\,(T_D F_x)(y-m),\qquad
               F_x(u)=F(x,u).
$$
$T_D$ 是两标准高斯以矩阵 $D$ 相关时的条件平均。增幅时 $D$ 也乘 $\sqrt b$，再按 $T_{1/\sqrt b}$ 即恰好恢复原联合高斯。这里只须有限个 $p$，例如取到 $64$ 即足够上节各次 Hölder，可同时令 $\sqrt b\,\|D\|\le1/4$。在两个放大后的分子配对中，将高斯均值移到 $\sqrt b(m+m')$，测试平均中的移位分别是 $\sqrt b m'$、$\sqrt b m$。由[移位的高斯升阶](../exit/resample.md#处理大量弱报告)及 Cauchy，上界变为
$$
      \|F_x\|_2\|F_{x'}\|_2
        \exp\big(b\langle m,m'\rangle
                    +C_b|D^* m|^2+C_b|D^* m'|^2\big).
$$
在 (6) 中用 $\|F_x\|_2$ 代 $|F(x)|$，保留全部指数在第二项。额外平方由 (7) 和 Hölder 支付。对 $F=1$ 的分母没有变化，故整个证明仍成立。
