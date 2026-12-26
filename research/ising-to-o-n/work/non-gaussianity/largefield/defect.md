# 首达当前图只能多一项沿同一端点列的二次修正

**研究推导，待复核。** 用[首达端点列](column.md#两种试验)的三维零场最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 及可积二荷纪录。固定未动侧离分界有正间隙的盒 $D$。本页先只给出首达前缀 $\omega$，在当前图 $q$ 中工作。记 $Y$ 为 $D$ 上所有颜色，$X=\sqrt2s_y$ 为活动端，初图与当前图的单色协方差分别是 $K,G$。写
$$
    a=\langle X^1 Y^1(f)\rangle_q,\qquad
    p_i=\langle X^1 Y_i^1\rangle_q/a,\qquad
    f_i=1/\sqrt n,\qquad p^{\mathsf T}f=1,\qquad n=R^3 .
$$
前缀边缘按 $a\,d\nu/V(w,f)$ 取。$w$ 允许是一枚真点。以下所有误差依此前缀概率趋零。

## 结论

对复向量场 $h=(h^1,\ldots,h^N)$，定义
$$
   \mathcal K(h)=\sum_\alpha (h^\alpha)^{\mathsf T}K h^\alpha,\qquad
              u_\alpha(h)=p^{\mathsf T}h^\alpha,\qquad
              d=\big(f^{\mathsf T}(G-K)f\big)_+ .
$$
平方及内积一律双线性。则 $d$ 紧，且
$$
    \boxed{\begin{aligned}
       \|G-K-d p p^{\mathsf T}\|_{\rm F}&\longrightarrow0,\\
        \langle e^{h\cdot Y}\rangle_q
           &\simeq \big(1+d\,u(h)\cdot u(h)/2\big)e^{\mathcal K(h)/2},\\
        a^{-1}\langle X^\alpha e^{h\cdot Y}\rangle_q
           &\simeq u_\alpha(h)e^{\mathcal K(h)/2}.
     \end{aligned}}                                                  \tag{1}
$$
后两行指**每个固定次数的实际位置系数张量与右侧相差的 Frobenius 范数趋零**，也包括在每个有界二范数球上的函数值一致逼近。无须给活动端的响应 $a$ 设下界。另有
$$
         \left\|\left(\frac N2 d p p^{\mathsf T}-K\right)_+
                                        \right\|_{\rm op}\to0 .     \tag{2}
$$
[至多漏掉一根](../spur/single.md)及[任意前缀的秩一方向](../spur/direction.md#结论)已经给有限个支配窗的一轴公式，甚至允许同时看全部前缀。本页固定一份真面首达，在未动侧给出实际位置张量和所有颜色共用的公式。所有位置同时只允许一个共同方向，它必须是首达后的端点列本身。若 $N=3,4$，则 $d\to0$，用[首根比较](../spur/lock.md#第一枚根不能单独消失)即可。另在牛顿平台上，[真首达的条件能量](../onset/atom.md)及[固定盒的推广](../overlap/level.md)已排除所有固定分量的 $d>0$。

## 端点列的空间上确界

有
$$
                     \sqrt n\,\max_i p_i\quad\text{紧} .           \tag{3}
$$
说明平滑性只从未动侧取得。将 $D$ 扩大固定小距离保留间隙。对每一组总次数 $0\le l\le2$ 的单位格差分 $\partial^l$，用[端点列 (6)](column.md#先验列和末图的控制)证明中的向量值反射，给出
$$
        \mathbb E\|\partial^l p\|_2\le C_l R^{-l}.
$$
在扩大盒上仍除原来的 $a$。前缀侧平方有界，另一平方为 $\sum_i\mathbb E[\partial^l Y_i^e\,\theta\partial^l Y_i^e]$。两端均离镜面至少 $cR$，每枚差分的谱乘子在余下转移上付 $C_l/R$，由[联合谱锥的差分](../../continuity/prediction.md#跨空带的微分)。未差分的镜像二点之和有界，由普通增长。再用一个光滑截断在大盒内延拓为周期表，导数仍有同阶估计。离散 Sobolev 给 (3)，确切地说将单位 Fourier 系数乘 $1+|k|^2$ 后用 Cauchy，$\sum_{k\in\mathbb Z^3}(1+|k|^2)^{-2}<\infty$，频率取每个方向的对称代表，乘子由至多二阶定标格差控制。同样有这份列在二范数下的胞投影小尾，亦可直接用端点列 (6)。

## 一枚活动端和整组矩

给定 $\omega$ 和真正的终点 $i$，在[末图试验](prefix.md#试验和结论)中写 $M_l^i$ 为 $Y$ 的第 $l$ 阶矩，$W_l$ 为初图高斯矩。由[末图位置表 (10)](prefix.md#从二阶到整个报告)，
$$
         \sum_i f_i p_i\|M_l^i-W_l\|_{\rm F}^2\longrightarrow0
$$
依前缀概率。由 (3)，也有
$$
         \sum_i p_i^2\|M_l^i-W_l\|_{\rm F}^2\longrightarrow0 .        \tag{4}
$$
将 $X^\alpha$ 与其余磁腿逐个配对，直接得到 (1) 末行的定阶结论。这里按**指定第一对**拆分，即使其它腿也在第 $\alpha$ 轴，删去这一整对后仍用所有颜色的 $M_l^i$。由[空轴中心矩 (1)](spareaxis.md#结论)、$\|G\|_{\rm F}+\|p\|$ 紧，展开指数时任意固定球上所需的尾均可统一略去。无外腿的级数同样成立。

## 确定修正方向

记 $D_0=G-K$。用 $A^i$ 表 $M_2^i$ 在一色上的矩阵。对每一 $i$ 及任意有号列 $z$，由[一根空轴的配对二次型 (1)](../reconnect/emptyaxis.md#指定接法的二次型)，
$$
       (p^{\mathsf T}z)(Gz)_i
                     \ \ge\ \sum_j p_j z_j(A^j z)_i .
$$
确实在当前图取两枚正端 $X,Y_i$，另两枚均用 $Y(z)$，并除以 $a$。给定 $X$ 接往 $j$ 时余下的指定一对就用 $A^j$。令 $E_i(j,l)=p_j(A^j-K)_{il}$，$D_i$ 是 $D_0$ 的第 $i$ 行视为列。于是
$$
          \operatorname{sym}(p D_i^{\mathsf T})
                  \succeq\operatorname{sym}E_i,\qquad
                     \sum_i\|E_i\|_{\rm F}^2=o_{\Pr}(1)
$$
由 (4)。左端的可能负特征值为 $(p^{\mathsf T}D_i-\|p\|\|D_i\|)/2$。因 $\|p\|\ge1/\|f\|$，遂有
$$
     \sum_i\operatorname{dist}(D_i,\mathbb R_+p)^2
        \le C\sum_i\|D_i\|\|E_i\|_{\rm F}
                      \le C\|D_0\|_{\rm F}
                          \left(\sum_i\|E_i\|_{\rm F}^2\right)^{1/2}.
$$
右侧趋零，因 $\|G\|_{\rm F}$ 紧，见[当前图比较 (4)–(6)](column.md#两条有限图估计)。对称性和 $p^{\mathsf T}f=1$ 遂给出 (1) 首行及 $d$ 的紧性。

## 各轴一起用同一个根

先在有界二范数球内取 $h=(v,\mathrm i w)$，其中 $v_i\ge |w_i|$ 逐点成立，$v,w$ 实，且 $v\ge\epsilon f$，$\epsilon>0$ 固定。令
$$
       P(t^2/2)=\langle e^{t h\cdot Y}\rangle_q,\qquad
       Q(t^2/2)=\frac{\langle X^1 e^{t h\cdot Y}\rangle_q}
                                  {a\,t\,p^{\mathsf T}v}.
$$
在 $t=0$ 按连续延拓。这里 $P,Q$ 仍是[单标签交错](../traceaxis/tilt.md#与普通源相同的交错)的两行。具体地，单参数乘数 $-\mathrm i t$ 下对应实锥方向 $(v,w)$，另给活动腿第一轴同一时间方向。由[实图锥及逼近](../../continuity/cone-source.md#实铁磁图)，在实根多项式上沿第一方向读，第二方向的对数导数在各实极点留数非负。逼近可取总反号对称，由球面多项式与边的二阶微分构造即有此性。合并成正负根对，还原参数后，$Q/P$ 是 $1/(1+\lambda s)$ 的正平均，$s=t^2/2$，$\lambda$ 为 $P$ 的根参数，也允许零项。可先在所有位置给第一方向补严格的正时间量，再连续取极限。因此根按
$\lambda_i\ge\mu_i\ge\lambda_{i+1}\ge0$ 交错，逃向零的指数部分相同。

由 (1) 末行和 $p^{\mathsf T}v\ge\epsilon$，$Q(s)$ 逼近 $\exp(s\mathcal K(h))$，各固定阶系数同时成立。故 $\sum_i\mu_i^2=o_{\Pr}(1)$，从而 $\sum_{i\ge2}\lambda_i^2=o_{\Pr}(1)$，且
$$
         0\le Q'(0)-(P'(0)-\lambda_1)\le\mu_1 .
$$
因此 $\lambda_1=d\,u(h)\cdot u(h)+o_{\Pr}(1)$，最后用 (1) 首行。其余因子合为高斯指数，正得 (1) 中行。这里大根参数随方向变，但对应的二次型已确定，不需要把不同方向的实根逐一追踪。

对任意给定次数，可把系数比较从上述方向延到整个有界球。具体先对实 $v,w$ 用 $v'=2(|v|+|w|)+f$，其中绝对值逐点取，考察方向 $(v'+z v,\mathrm i z w)$，$z\in[-1,1]$。取关于 $z$ 的最高次系数便得到 $(v,\mathrm i w)$ 的同阶比较。再对 $w$ 乘一个实参数并读各次系数，即可去掉 $\mathrm i$。极化后也允许各腿分别用不同的测试。所有插值只用固定数目的实值及固定系数，故误差仍对有界测试一致。

取 $v$ 为任一实单位空间列。沿有界参数的确定性子列，令 $K(v,v)\to k_*$，$d(p^{\mathsf T}v)^2\to b_*$。上述单位置窗在全部 $N$ 根实轴上的极限特征函数为
$$
          (1-b_*|t|^2/2)\exp(-k_*|t|^2/2).
$$
若 $k_*=0$，有界性给 $b_*=0$。否则相应密度是方差 $k_*$ 的高斯密度乘
$1+(b_*/(2k_*))(|x|^2/k_*-N)$，故 $N b_*/2\le k_*$。这给 (2)，即使 $v$ 在当前图中选择。形式上若某个门槛以正概率违反，先限于所有紧量有统一上界，各个固定次数的比较误差趋零的确定性样本，再逐份选到违反该门槛的 $v$，由紧性取极限即矛盾。

## 恢复完整位置范数

因 $K$ 的胞投影余量在二范数趋零，$p$ 也有同样的小尾，(1) 首行表明先令 $R\to\infty$ 再令胞径趋零，余投影 $Q_m$ 下 $\|Q_mGQ_m\|_{\rm F}$ 依概率趋零。对两份独立当前图自旋，用[两份样本的投影重叠](prefix.md#从二阶到整个报告)。投影重叠二次矩由该范数平方控制，普通重叠任一固定次矩由空轴中心矩及 $\|G\|_{\rm F}$ 的紧性控制，故实际矩任一槽在高模的部分均可略去。右侧比较项由 $K,p$ 的小尾直接成立。余下有限胞投影上的张量只需上述极化比较，得完整 Frobenius 结论。

## 余项为零的一种判据

将 $p$ 在格胞常数空间中作等距嵌入。它由[端点列 (6)](column.md#先验列和末图的控制)的小尾与紧性可取强二次均值拓扑的分布极限。若沿某份共同极限中 $d>0$，(2) 表明此时
$$
                p\in\operatorname{Ran}K^{1/2},\qquad
                 \|K^{-1/2}p\|^2\le 2/(N d).
$$
这里 $K$ 已取极限，零空间按正交补处理。确实将 (2) 用于任意测试，再由 Hilbert 空间的有界泛函表示即可。尤其若能让未动侧盒向分界面逼近，并对同一归一和同一前缀证明端点密度所需的这份能量发散，就能排除相应的额外根。当前只给出了每个固定盒上的必要条件。
