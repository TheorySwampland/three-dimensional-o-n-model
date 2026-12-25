# 在两份固定端柱之间加同点耦合

承接[一臂的幂次增益](soft.md)，仍在三维自由 XY 的 $\beta_\chi$ 作条件推导。这里证明，假如固定端曲率很大，则在两份柱的中间区域加上足以压低**所有磁线性组合**的同点耦合后，端点的反对称响应仍须保留。所需的输入是该页 (1)、$X_R\asymp R^3a_R^2$ 以及 $a_R$ 正则变化，指数 $-\Delta$，$1/2<\Delta\le3/4$。不要求平方泡图估计。

## 结论

取标准柱 $[0,2R+2]\times B_R$，$B_R=[-4R,4R]^2$，侧壁自由，删去固定端层后其作用化为两张场表 $u,v$，各在相邻内层为 $\beta_\chi$。取两份相同模型，相同纵场 $h=u+v$，在距两端至少 $c_0R$ 的任一中段 $D$ 加入层间项
$$
               \lambda\sum_{i\in D} s_i\cdot s'_i .
$$
令 $Y_i=s_i^2$ 是第二分量，以 $Y'_i$ 表示另一份。定义

$$
 K^-_\lambda(i,j)=\tfrac12\langle(Y_i-Y'_i)(Y_j-Y'_j)\rangle_\lambda,
 \qquad
 T^-_\lambda=u^{\mathsf T} K^-_\lambda v .
$$

令 $T=T_R\ge1$ 是曲率纪录。取 $0<\eta<\delta/3$，其中 $\delta$ 见[一臂界](soft.md)。令 $r=\lfloor c_1 R T^{-\eta}\rfloor$，$c_1>0$ 固定足够小。可取固定 $c_2>0$，使在 $\lambda=c_2/X_r$ 下有

$$
 \boxed{\begin{aligned}
 T^-_\lambda &\ge T\big[1-C T^{-\delta+3\eta}\big],\\
 0\preceq K^-_\lambda|_{D\times D}
        &\preceq (2\lambda)^{-1}\operatorname{Id}
          \preceq C X_R T^{-\eta(3-2\Delta-\epsilon)}
                                    \operatorname{Id}.              \tag{1}
 \end{aligned}}
$$

第二行的 $\epsilon>0$ 任意。$K^-_\lambda$ 还逐点非负。因 $T_R\le C R$，所有大纪录的 $r$ 仍趋于无穷。第一行也适用于各层间强度分别在 $[0,c_2/X_r]$ 的任意表。作为对照，若 $D$ 分隔两端，则在固定柱上先取 $\lambda\to\infty$，有 $T^-_\lambda\to0$。因这时两份自旋在 $D$ 上重合，给定它们之后，两个端点的差均值分别为零，左右侧条件独立。

## 层间增边的有限图比较

更一般地，取任意有限铁磁 XY 图，两副本上有相同的非负纵场 $h=u+v$，各点只允许在两份对应点间加竖边。记 $K^{ab}$ 是两横向腿分属副本 $a,b$ 的核，$m_i(\lambda)$ 是任一副本的第一坐标均值。竖边强度为 $\lambda_i$。有

$$
 T^-_\lambda\ge T^-_0-2\sum_i\lambda_i m_i(\lambda)^2 .               \tag{2}
$$

确实，两份的左场归入同一标签，右场也如此，由[相位单调性](../../lee/phase/rayleigh.md)得 $u^{\mathsf T}(K^{11}+K^{12})v\ge T^-_0$，而 $K^-=K^{11}-K^{12}$。现从零开始线性增大各竖边。在中间参数处，[横向普通边导数 (2)](../../large-charge/derivative.md)给出

$$
 \partial_{\lambda_i}(u^{\mathsf T} K^{12}v)
 \le (K^{11}u)_i(K^{22}v)_i+(K^{21}u)_i(K^{12}v)_i
 \le m_i(\lambda)^2.
$$

最后一步用非负性、两份对称性及 Ward 等式 $(K^{11}+K^{12})h=m$，再由 Ginibre 将均值放大到最终耦合。积分即得。这里没有假设 $T^-_\lambda$ 本身对耦合单调。核 $K^-_\lambda$ 的逐点非负性来自[一次折叠](../../ising-iii/vector.md#一次折叠的正性)，两组同向场只加在和变量的第一分量上，同点竖边权是内积的正函数。

## 小盒内真实的双层磁化

下面证明
$$
           \sup_{i\in D}m_i(\lambda)\le C a_r T^\theta
                \qquad(0\le\lambda_i\le c_2/X_r).                    \tag{3}
$$

固定 $i\in D$，补齐其周围半径 $r+1$ 的立方盒，取 $c_1$ 使该盒不见两个端点场。将两份盒外均固定到第一轴正向，且半径 $r$ 的盒内所有竖边均增到 $\lambda_*=c_2/X_r$。由 Ginibre，只须估计这两份盒在中心的磁化。以下把中心平移至零，记 $G$ 为一份自由小盒的零场单分量二点，$m^0$ 为仅有外部固定时的单份磁化表。

在两份小盒上用共同强度 $t$ 的竖边，$0\le t\le\lambda_*$，$P$ 表示交换两份的置换矩阵，$K(t)$ 为含固定边界的整个横向核，$m(t)$ 为对应均值。固定边界只在小盒内部的边沿诱导相同的非负场。用普通边导数和 Ward，有逐项微分不等式

$$
 K'(t)\le K(t)P K(t),\qquad m'(t)\le K(t)P m(t).
$$

初值 $K(0)\le\mathcal G=\operatorname{diag}(G,G)$，且 $P\mathcal G=\mathcal G P$。右端在非负锥内逐项不减，故与等式解比较，得到每份的均值上界
$$
              m(t)_{\rm 单份}\le (1-tG)^{-1}m^0 .
$$
其中矩阵上界为 $(1-t\mathcal G P)^{-1}\mathcal G$，均由收敛的几何级数定义。$G$ 的行和至多 $C X_r$，减小 $c_2$ 即保证收敛。

令 $d_j=1+r-|j|_\infty$，固定 $\Delta<b<1$。由 (1) 所用的一臂估计，在距边界 $d_j$ 的点使用半径 $\lfloor d_j/6\rfloor$，得

$$
 m^0_j\le C a_r T^\theta (r/d_j)^b,
 \qquad G(x,j)\le C a_r^2
        \left(\frac{r}{1+|x-j|_\infty}\right)^{2b}.
$$

这里用了二点正则变化及轴向比较，有限个小距离取单点界。对 $1\le l\le4r$，$|x-j|_\infty\le l$ 内的 $\sum_j d_j^{-b}\le C l^{3-b}$，因为每一边界平层只含 $O(l^2)$ 个点且 $b<1$。按距离二进求和，因 $3-3b>0$ 得

$$
       \max_x \sum_j G(x,j)(r/d_j)^b\le C r^3 a_r^2\le C' X_r .
$$

故 $(Gm^0)_x\le C X_r a_r T^\theta$ 对所有 $x$ 成立。余下各步只用行和，零步只读中心，证得 (3)。特别地，边界层的单点磁化不能直接用中心上界替代。

## 差场的高斯支配

对任意两份独立同律的随机自旋，先在 $D$ 上用共同正强度 $\lambda$ 重新加权。由于单位长度，去掉常数后权为 $\exp(-\lambda\sum_D |s_i-s'_i|^2/2)$。设 $f$ 是 $D$ 上任意向量表。则

$$
 \left\langle\exp\sum_D f_i\cdot(s_i-s'_i)\right\rangle_\lambda
     \le \exp\left(\frac1{2\lambda}\sum_D |f_i|^2\right).             \tag{4}
$$

确实，配方后分子是把高斯核中心移到 $f/\lambda$ 的积分。取 Fourier 变换，差变量的特征函数是原单份特征函数的模平方，非负，故积分在移位零处最大。取二阶即给 (1) 第二行的第一项上界。对 $X_r/X_R$ 用正则变化得到余下部分。此证明允许单份律包含两端的强场。

最后由 (2)、(3)，损失至多 $C R^3 a_r^2 T^{2\theta}/X_r\le C(R/r)^3 T^{2\theta}$，即 (1) 第一行。若能证明在这种分隔带上，只要 $\lambda X_R\to\infty$，双层的端点反对称响应便损失固定比例，就可排除无界纪录。当前的 (4) 仅控制中段线性观测，并未给出这个屏蔽结论。
