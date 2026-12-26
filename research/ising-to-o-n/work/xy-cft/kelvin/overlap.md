# 非共形磁报告的双侧重合指数严格超过五分之三

**研究推导，待复核。** 取三维 $\beta_\chi$ 零场自由 XY 的伸缩协变磁极限 $\Phi$，分量协方差 $\delta_{ab}|x-y|^{-q}$，无接触，$1<q=2\Delta<2$。沿用[特殊共形拉回和真实白噪声报告](../packing.md#比较的量)的 $g_v,\omega_v,\Phi_v$，以及任一避开极点的有界开球 $D$。设
$$
       \chi=3/2-\Delta,\qquad
       P_{v,r}=\mathcal L\big((\Phi_v+r^\chi W)|_D\big)
$$
其中 $W$ 为两分量独立标准白噪声。总变差按上确界约定。下述估计不要求标准柱曲率或正边界幂次。它加强[双侧平方根以上指数](../concentration/power.md)，仍未得到相反方向的实际格点比较。

## 结论

令
$$
       \sigma_*=\min(q+1,5/2),\qquad
       \gamma_\sigma=\frac{\sigma-1/2}{\sigma+1/2},
          \qquad \gamma_*=\gamma_{\sigma_*}>\frac35 .
$$
若磁场不共形，则对每个 $v\ne0$ 及上述 $D$，任意 $0<\alpha<\gamma_*$ 都有
$$
 \boxed{\qquad
        1-\|P_{v,r}-P_{0,r}\|_{\rm TV}\le 2e^{-c r^{-\alpha}}
                                    \qquad(r\downarrow0).
       \qquad}                                                      \tag{1}
$$
仅用 $O(r^{-3})$ 个光滑磁窗也成立。还可使 $\alpha$ **严格超过** $\gamma_*$，幅度依赖于失效的磁矩阶数。具体地，设 $k$ 为任一有非零特殊共形一阶响应的偶磁矩阶数，$k\ge4$。只要有 $2<\sigma<\sigma_*$、$a>1$ 满足
$$
   \boxed{\quad
    \alpha<a\gamma_\sigma,\qquad
    \alpha<a-2k\chi(a-1),\qquad
    (k-2\sigma/q)_+ \chi(a-1)<\alpha\,\sigma(1-1/q),
    \quad}                                                         \tag{2}
$$
则 (1) 仍成立，读数可用 $O(r^{-3a})$ 个窗。确实在 $\sigma=\sigma_*,a=1,\alpha=\gamma_*$ 处后两式严格，故先取 $a$ 略大于一，再取 $\sigma$ 充分接近 $\sigma_*$，即可超过 $\gamma_*$。若四点已经失效，可取任意
$$
                   \alpha<\frac{8\chi\gamma_*}{8\chi+\gamma_*-1}.
$$
这是令前两式右侧相等再取极限，第三式在该处严格。对 $q\le3/2$ 可用 $4-2\sigma_*/q=2(1-1/q)$ 检查，对 $q\ge3/2$ 则 $\sigma_*(1-1/q)\ge5/6$。

第一项直接来自两处幂次的改善。对[向量层平方](../concentration/vector.md)和[自归一指数](../concentration/resolvent.md)改用[混色两侧热隙](sandwich.md)及[成对高度的投影估计](height.md)，允许损失任意小幂。第二项使用比噪声分辨率更小的磁窗。信号因而很弱，需要在乘积的每个位置保留弱振幅的 $k$ 次幂。

## 抵消低阶的向量测试

固定光滑实向量磁窗 $f$，支在单位球内。令 $\mathscr M_g Y=\omega_g^\Delta Y\circ g$，并以 $g_b$ 表特殊共形映射。可使
$$
      c_k(b)=E[(\mathscr M_{g_b}\Phi)(f)]^k
$$
在零点有非零梯度，这里幂取在期望内。确实对给定的非零 $k$ 阶响应先取互离小窗再极化，或由[生成元到有限共形](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)的逆否命题取某阶。二点已有拉回律。考虑
$$
          C(t)=\big(2-2\cos t\big)^{k/2}
             =\sum_{j=0}^{k/2} c_j\cos(jt)=t^k+O(t^{k+2}).
$$
取 $s=r^a$，$a\ge1$。选充分小的固定 $c_0>0$，置 $\lambda=c_0(s/r)^\chi$。每个中心读 $Y_{z,s}=s^\Delta Y(z+s\,\cdot)$。若实际局部测试为 $g$，计算有界读数
$$
          \sum_j c_j e^{j^2 c_0^2\|g\|_2^2/2}
                            \cos\big(j\lambda Y_{z,s}(g)\big).
$$
因为该单位下噪声标准差为 $(r/s)^\chi$，积掉噪声精确得到对信号窗 $X$ 的 $C(\lambda X)$。实际测试将在一族固定的紧参数集上变化，因而系数有共同上界。再对内部两坐标分别反号取平均。

在积分噪声后的记号中，令 $C_\lambda(\Psi)$ 表上述内部平均后的 $C(\lambda\Psi(f))$。作[方向、尺度和特殊参数平均](../concentration/power.md#带方向的磁探针)，
$$
       A_\lambda(\Psi)=\int R a_0\,
                 C_\lambda(\mathscr M_{tR g_b}\Psi)
                            \xi(t)\rho(b)\,dt\,db\,dR .
$$
$a_0=\nabla c_k(0)/|\nabla c_k(0)|$，$R$ 在 $O(3)$ 上 Haar 均匀，$\xi,\rho$ 分别为靠近一和零的光滑紧支概率密度。变换实际只改变磁窗，所用噪声修正系数总按改变后的实际窗取。$A_\lambda$ 对空间正交群按向量协变。由磁窗换元及全矩界，$E C_\lambda(\mathscr M_{g_b}\Phi)=\lambda^k(c_k(b)+O(\lambda^2))$，余项一致到二阶导数。由[重心公式](../packing.md#构造局部读数)及原场相似不变性，局部原律均值为零，在变形律下为
$$
           s\lambda^k\big(c_* b_z+O(\lambda^2+s)\big),\qquad
          b_z=\omega_v(z)(v-|v|^2 z),\qquad
          c_*=\tfrac13\int t\, a_0\cdot\nabla c_k(b)
                               \xi(t)\rho(b)\,dt\, db>0 .
$$
在 $D$ 内选一小球、单位向量 $e$ 和球内光滑非负单位积分权，使 $e\cdot b_z$ 有正下界。对相同中心权下的 $e$ 分量积分，两报告实际有界统计量的均值至少相差 $c s\lambda^k$。

## 一次积分保留每个点的弱振幅

取任意 $n\ge2$ 个固定中心的向量读数 $A_{i,\lambda}$，按各自中心的 $s$ 单位读取真场。允许前节紧支光滑密度换成位置相关、有共同绝对积分上界的有号密度，或对参数密度作一次导数，只要保持向量协变、窗形有共同上界。置
$$
      h_i=\min\left(1,\sum_{j\ne i}\frac{s}{|x_i-x_j|}\right),
 \qquad L_i'=1+\sum_{j\ne i}\min(1,s/|x_i-x_j|)^q .
$$
对任何固定单位向量 $e$，$s\le\lambda\le1$，有
$$
 \left|E\prod_i e\cdot A_{i,\lambda}\right|
     \le [C_k(1+\log(1/s))^{C_k}]^n
             \prod_i h_i^\sigma \min(1,\lambda^k(L_i')^{k/2}).       \tag{3}
$$
这里及以下常数可依赖 $\sigma$ 和固定模板。先让每点的 $\lambda_i$ 在实区间 $[-1,1]$ 内单独变化。由[两侧热隙 (1)](sandwich.md)，并按[向量多项式的大圆平均](../concentration/vector.md#向量读数)，左侧至多 $C_k^n\prod h_i^\sigma$。这一步只需热隙指数可取到 $\sigma$，不使用高度配对估计。

按 $2^d\le L_i'<2^{d+1}$ 分组。对 $\lambda 2^{d/2}\le1$ 的组令 $\lambda_i=2^{-d/2}z_d$，其它组不变。所得整函数在所有 $|z_d|\le2$ 时模至多 $C_k^n$。确实展开有界个指数后，模只涉及虚部的实磁指数矩。两中心窗的绝对二点费用至多
$$
              C\min(1,s/|x_i-x_j|)^q
$$
且对角有界。用 $2|u_i u_j|\le|u_i|^2+|u_j|^2$，各虚部系数 $u_i$ 满足 $\sum_i L_i'|u_i|^2\le C_k n$，故 Wick 上盖足够。每个变量 $z_d$ 在零点分别有至少 $m_d=k\,\#\{i\text{ 在本组}\}$ 阶消失，因每个模板都从 $k$ 次开始。

取总次数 $D_0=\lceil C'_k n(1+\log(1/s))\rceil$ 的 Taylor 截断。在实立方体上沿每条通过零点的复直线作一元截断，误差至多 $C_k^n 2^{-D_0}$。由于中心在有界域、$h_i\ge c s$ 且 $\lambda\ge s$，可使误差不超过 $(c s)^{(k+\sigma+1)n}$。截断保留各变量的消失阶。在实区间 $[-1,1]$ 上模至多 $B$、零点消失 $m$ 阶的次数至多 $D_0$ 多项式，在 $x$ 处的模至多
$$
                         B(eD_0 |x|/m)^m .
$$
事实上由 $z=(w+w^{-1})/2$ 和最大模原理，半径 $m/D_0$ 的复圆上模至多 $B e^m$，除以 $z^m$ 后再用最大模原理，圆外实点用原上界。逐变量应用，代回 $z_d=\lambda 2^{d/2}$。额外因子 $\prod_d (e D_0/m_d)^{m_d}$ 至多为 $(C_k(1+\log(1/s))^{C_k})^n$，因为组数至多 $C(1+\log n)$，分组熵至多为组数的对数。这里取 $n\le 1/s$，已足本节以后使用。保留原上界和所得上界二者较小，逐变量即得 (3)。

## 整表平方和与两个方向

记 $p$ 为正偶数，$4p\le1/s$。条件
$$
               \lambda^{(k-2\sigma/q)_+}\ge (4p)^{-\sigma(1-1/q)}   \tag{4}
$$
下，对[向量层平方](../concentration/vector.md#等间隔层的平方平均)的 $4p$ 枚位置使用 (3)，再用[稠密点余量 (5)](height.md#稠密点的额外费用)，得到
$$
  \left\|\left(\frac1m\sum_{j=1}^m B_j^2\right)^{1/2}\right\|_{4p}
      \le C_\epsilon s^{-\epsilon}\lambda^k
                            \big(s+(ps)^\sigma\big)
$$
于 $m\asymp s^{-1}$ 张等距平面。这里 $B_j$ 是一张平面内的有界权切向积分，读法向分量。第一项也损失小幂。用[可逆整层转移](../concentration/resolvent.md#反射时间排列不变的变系数)，对同一模板的法向平移，再对模板密度的一次导数作相同估计，得整个主项积分的 $p$ 阶范数至多
$$
             C_\epsilon s^{-\epsilon}\lambda^k\sqrt{ps}\,
                                   \big(s+(ps)^\sigma\big).          \tag{5}
$$
原格可逆性只在固定物理比例及有限板数取极限时使用。

在原律积分噪声后，整个信号就是这种主项。在变形律先以 $y=g_v(z)$ 换元，在[变形后的主项](../concentration/power.md#变形后的主项)中把重心公式中的特殊参数 $s b_z$ 先换成零，旋转及倍率吸到模板参数内。主项对应三个固定坐标方向的向量积分，仍满足 (5)。形状的法向导数只作用在标量权与参数密度上，故 (3) 中的低阶消失完全保留。剩下的项通过平移参数 $b$ 改写成有号密度，总变差 $O(s)$。此处不要求镜奇，对余项的中心化积分由[普通偶读数的三维估计 (2)](../concentration/sharp.md#一般偶读数的粗指数)得 $C p s^2$，该步没有柱曲率前提。两律各自的白噪声涨落由固定分色至多 $C\sqrt p\,s^{3/2}$，因为实际报告读数有统一上界。

取 $p$ 为 $r^{-\alpha}$ 向下取偶数。若 $a=1$ 且 $\alpha<\gamma_*$，先取 $\sigma$ 使得 $\alpha<\gamma_\sigma$。若 $a>1$ 则用 (2)。两种情形都有 (4)。第二个指数条件给 $\sqrt{ps}=o(\lambda^k)$，故余项及噪声都是 $o(s\lambda^k)$。第一个指数条件等价于 $(a-\alpha)(\sigma+1/2)>a$，故取充分小的 $\epsilon$ 后 (5) 亦为 $o(s\lambda^k)$。在两均值中点判决，Markov 不等式给出 (1)。

若只取有限报告，可在各个边长 $s$ 的格内独立抽一个中心及一个模板，按中心权的格质量求积。给定报告时有界独立误差仍为 $O(\sqrt p\,s^{3/2})$，故可为两种律选同一张确定表。每个固定 $r$ 的[原格读法](../packing.md#格点读法)不需要缩放极限有已知收敛速率。因此只须对某一个 $v,D$ 沿趋零分辨率的子列，证明重合质量至少为 $\exp(-o(r^{-\gamma_*}))$，就能排除所有非共形磁极限。此处尚未证明这条重合下界。
