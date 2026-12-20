# Q1　反射面的法向导数给出的严格红外界

这里在每条切边上保留球面的单位长度约束。由此得到全部非零动量上一致的红外改进，并将有序半直线推进到 $(N-1/10)G(0)$。以下为研究证明，尚待独立复核。

## 一　有限周期界

取边长均为同一个偶数 $L\ge4$ 的三维环面，无场、单位球面、最近邻权 $\exp(\beta\sum_{ij}s_i\cdot s_j)$，每边计一次。令
$$
 u=\langle s_0\cdot s_{e_1}\rangle,\quad
 t=\langle(s_0\cdot s_{e_1})^2\rangle,\quad
 \eta=\frac{2\beta u^2}{Nu+2\beta t},\qquad
 S(k)=V^{-1}\left\langle\left|\sum_j e^{\mathrm i k\cdot j}s_j\right|^2\right\rangle .
$$
则在 $\beta>0$ 时
$$
      \boxed{\qquad \beta\lambda(k) S(k)\le N-\eta
                  \qquad(k\ne0).\qquad}                              \tag{1}
$$
这里 $\lambda(k)=2\sum_{\nu=1}^3(1-\cos k_\nu)$。有 $u>0$，例如去掉指定边后由幂展开知其点积均值非负，再加边时导数是严格正的方差。显然 $0<\eta\le1$。

固定单位向量 $v$。在权
$\exp(-\frac\beta2\sum_{ij}|s_i-s_j|^2)$
中把每个 $s_i$ 换成 $s_i+\epsilon h_i v$，先验仍在原球面上。记配分为 $Z_\epsilon(h)$，$Z=Z_0$。写 $\mathcal L$ 为正格点 Laplace 算子，$E(h)=\sum_{ij}(h_i-h_j)^2$。则
$$
   Q(h)=-Z''_0(h)/Z
        =\beta E(h)-\beta^2\left\langle
             \left(\sum_i(\mathcal Lh)_i v\cdot s_i\right)^2\right\rangle .
$$
将证 $Q(h)\ge(\beta\eta/N) E(h)$。取正弦、余弦并用旋转对称性即得 (1)。

## 二　反射损失是一个平方

沿坐标方向从键中间剖成互为镜像的半盒，含周期接缝共两张切面，切边集记为 $B$。将两半上的数据用反射对齐，记为 $h_+,h_-$。将各半复制到全盒，记所得为 $h^+,h^-$。切边 $e$ 两端差记作 $b_e=h_{+,e}-h_{-,e}$。

每条切边引入独立的 $N$ 维标准高斯变量 $y_e$，利用
$$
 e^{-\beta |a-b|^2/2}
 =\int e^{\sqrt\beta\, y\cdot a-\beta |a|^2}
       e^{\sqrt\beta\, y\cdot b-\beta |b|^2}\,d\gamma(y).
$$
记 $F_\epsilon(h_\pm)$ 为各半盒积分，含内部权和每条切边分属该半的指数因子。内积取乘积高斯测度，则
$$
 Z_\epsilon(h)=\langle F_\epsilon(h_+),F_\epsilon(h_-)\rangle_\gamma,\qquad
 Z_\epsilon(h^\pm)=\|F_\epsilon(h_\pm)\|^2 .
$$
在零处两半相同，记为 $F$，$\|F\|^2=Z$。以 $U=\dot F(h_+)-\dot F(h_-)$ 记一阶导数之差。直接取二阶导数得
$$
 Q(h)-\tfrac12[Q(h^+)+Q(h^-)]=\|U\|^2/Z,\qquad
 E(h)-\tfrac12[E(h^+)+E(h^-)]=\sum_{e\in B} b_e^2 .                  \tag{2}
$$
以下对第一式右端作定量下界。微分、积分和高斯分部积分均合法，因为半盒有限，自旋有界，所需各阶导数至多按多项式乘线性指数增长。

## 三　由球面约束构造正交测试

在第 $e$ 个高斯变量中写 $a_{e,j}=\partial_{y_{e,j}}$，其伴随为 $a^*_{e,j}=y_{e,j}-a_{e,j}$。令
$$
   P_e=\sum_j a_{e,j}^2-\beta,\quad A_e=v\cdot\nabla_{y_e},\quad
   W_e=P_e^* A_e F .
$$
在零位移下，切边单端因子的 Laplace 特征值恰为 $\beta|s|^2=\beta$。有位移时特征值为 $\beta |s+\epsilon h_{\pm,e}v|^2$。因此
$$
       P_e F=0,\qquad P_e U=2\sqrt\beta\,b_e A_e F .                 \tag{3}
$$
内部权对位移的所有一阶响应都被 $P_e$ 消掉。由不同变量对易和 $P_e A_f F=0$，有
$$
       \langle W_e,W_f\rangle_\gamma=0\quad(e\ne f),\qquad
       \langle U,W_e\rangle_\gamma=2\sqrt\beta\,b_e\|A_eF\|^2 .
$$
再用 $[P_e,P_e^*]=2N+4\sum_j a_{e,j}^*a_{e,j}$，得
$$
       \|W_e\|^2=2N\|A_eF\|^2+4\sum_j\|a_{e,j} A_eF\|^2.
$$
把两半重新合并。若切边两端为 $i,j$，则每半的 $A_e$ 插入本端自旋的 $v$ 分量乘 $\sqrt\beta$。第二个导数在两端配对求和又插入 $\beta\,s_i\cdot s_j$。由全局旋转对称性，
$$
       \|A_eF\|^2/Z=\beta u/N,\qquad
       \sum_j\|a_{e,j} A_eF\|^2/Z=\beta^2 t/N .
$$
所以由正交投影，
$$
 \frac{\|U\|^2}{Z}\ge
 \sum_{e\in B}\frac{4\beta b_e^2\|A_e F\|^4}{Z\|W_e\|^2}
      =\frac{\beta\eta}{N}\sum_{e\in B}b_e^2 .                     \tag{4}
$$

## 四　同时收回所有边

令 $T=Q-(\beta\eta/N)E$。由 (2)、(4)，每次反射均有 $2T(h)\ge T(h^+)+T(h^-)$，常数只读零位移下的同一张环面。固定待检验 $h$ 的有限值域，在所有取这些值的函数中取 $T$ 最小者，再选其中两端不等的边数最少者。若仍有一条不等边，穿过它作上述切割。两种复制都必须保持最小值，但两种复制的不等边数的平均恰好少了所有不等切边，矛盾。常值时 $T=0$，证毕。

## 五　有序半直线

下文取 $N\ge3$。仍记 $u,t,\eta$ 为周期极限的相应量。由[球面分类](../continuity/sphere.md)和[全盒二阶矩](loop.md)，对 (1) 在非零频率求和并取极限得到
$$
    \beta m_*^2\ge\beta-(N-\eta)G(0),\qquad
    \delta=N-6\beta(1-u)\ge\eta .                                  \tag{5}
$$
第二式直接由 (1) 平均得到。还可用[全动量弦界式 (5)](corner.md)将第一式右端再加 $c_*(\delta-\eta)\ge0$。

给定原点自旋为第一轴，邻点纵向方差为 $t-u^2$，任一横向二阶矩为 $(1-t)/(N-1)$。由[轴向协方差支配](../ising-ii/lorentz.md)前者不超过后者。故令 $b=\beta/N$，
$$
       t\le u^2+(1-u^2)/N,\qquad
       \eta\ge f(b,u):=\frac{2b u^2}{u+2b(1+2u^2)/3}.
$$
$f$ 对两个正变量均严格递增。实际读数 $u$ 随 $\beta$ 不减，故 $\beta+G(0) f(\beta/N,u)$ 为严格递增的有序检验量。

特别有
$$
 \boxed{\quad \beta\ge (N-1/10)G(0)\quad\Longrightarrow\quad m_*(\beta)>0 .\quad} \tag{6}
$$
确实 $G(0)>1/4$（下证），此时 $b\ge29/120$。先由 $\delta\ge0$ 得 $u\ge9/29$，继而
$\eta\ge f(29/120,9/29)>9/100$。再用一次 (5)，
$$
    u\ge1-\frac{N-9/100}{6\beta}
        \ge1-\frac{2(N-9/100)}{3(N-1/10)}
        \ge48/145 .
$$
代入 $f(29/120,48/145)>1/10$ 即得 (6)。因此重入两点都必须严格落在此半直线左侧。

为使所用常数可独立检查，设 $p_{2j}=\int(\sum_i\cos k_i/3)^{2j}\,dk$，取概率 Haar 测度。由对称和几何级数，$6G(0)=\sum_{j\ge0}p_{2j}$。在零点和全交错点周围取两个互不相交的半径 $\sqrt6$ 球，积分给
$$
 p_{2j}\ge 2\left(\frac{6}{4\pi}\right)^{3/2}
                  \frac{\Gamma(2j+1)}{\Gamma(2j+5/2)}
         \ge 2\left(\frac{3}{4\pi(j+1)}\right)^{3/2}.
$$
第一步用 $\cos x\ge 1-x^2/2$ 和径向 Beta 积分，第二步用 $\Gamma(z+1/2)/\Gamma(z)\le\sqrt z$ 及递推。故 $j\ge145$ 的和至少 $4(3/(4\pi))^{3/2}/\sqrt{146}>0.038$。前段按三轴步数分类，闭路在每轴上正负步数相等，得到以下有理数证书。

```python
from fractions import Fraction as F
from math import comb
p = sum(F(comb(2*j, j), 36**j) *
        sum(comb(j, k)**2 * comb(2*k, k) for k in range(j+1))
        for j in range(145))
assert p > F(14776, 10000)
assert 16 * F(21, 88)**3 / 146 > F(38, 1000)**2
```

两段相加大于 $1.5$。以上只提取了各切边一个正交方向，余下的平方尚未估计到能判别全部有序点的程度。
