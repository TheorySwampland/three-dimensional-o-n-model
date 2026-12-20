# Q1　横向高斯场固定后的全格单调性

有限无自环图，$N\ge3$，边强 $tJ_{ij}$，$J_{ij}\ge0$。纵场取 $\sqrt t\,h_iX_i$，$h_i\ge0$ 固定，允许为零。写 $s_i=(X_i,u_i)$，$u_i\in\mathbb R^{N-1}$，$b_i=\sqrt t\,|X_i|$。对每条无向边独立取标准 $(N-1)$ 维高斯向量 $\xi_e$，独立于自旋，并记录
$$
 G_{ij}=\sqrt{J_{ij}}(u_i+u_j)+t^{-1/2}\xi_{ij},\qquad
 a_i=\left|\sum_{j\sim i}\sqrt{J_{ij}}G_{ij}\right|,\qquad
 d_i=\sum_{j\sim i}J_{ij}.                                          \tag{1}
$$

**定理。** 给定 $a$，$b$ 的条件联合律满足 FKG。取任意 $0<\alpha\le\theta$ 及任意两张非负记录 $a'\le a$，则
$$
          \boxed{\quad
             \mathcal L_{\theta}(b\mid a')
                    \ \succeq\ \mathcal L_{\alpha}(b\mid a).
                 \quad}                                             \tag{2}
$$
序指对每个有界逐坐标非降函数比较均值。两边使用下文的显式核，即便记录不在支持中也有定义。因此对任意非负整数 $k_i$，
$$
 \theta^{\sum k_i/2}\mathbb E_\theta\!\left[\prod_i X_i^{k_i}
                                     \mid a'\right]
 \ \ge\ \alpha^{\sum k_i/2}\mathbb E_\alpha\!\left[\prod_i X_i^{k_i}
                                     \mid a\right]\ge0 .             \tag{3}
$$
这把全格的缩放单轴比较转为另一张记录的比较。记录本身随温度变化，不能去掉条件直接使用 (2)，见[无条件反例](pressure.md)。

## 一　条件核

把观测的高斯密度乘入自旋密度，横向边项正好消去。余下与横向有关的指数为
$$
   t\sum_i u_i\cdot\sum_{j\sim i}\sqrt{J_{ij}}G_{ij}
                  -\frac t2\sum_i d_i|u_i|^2.
$$
所以给定所有 $G$ 与只给定 $a$ 产生同一份 $b$ 和纵号 $\sigma_i$ 的核。令 $p=(N-3)/2$，$\Phi_k(x)$ 为单位球面单坐标指数矩。联合密度相对 $db$ 和符号计数测度正比于
$$
 \prod_i \left[
   e^{d_i b_i^2/2} W_{t,a_i}(b_i)\right]\,
 \exp\left(\sum_{ij}J_{ij} b_i b_j\sigma_i\sigma_j
                          +\sum_i h_i b_i\sigma_i\right),            \tag{4}
$$
其中边只计一次，
$$
 W_{t,a}(b)=(t-b^2)^p\Phi_{N-1}\!\left(a\sqrt{t(t-b^2)}\right)
                             \mathbf1_{0<b<\sqrt t}.
$$
特别注意 $e^{d_i b_i^2/2}$ 的正号和 $a$ 的归一化。将符号求和得到的配分 $Z(b)$ 逐坐标非降且对数超模，由符号 Griffiths 不等式逐次求导即可（参见[奇点的一维积分](parity.md)）。这证明 $b$ 律的 FKG 性质。给定 $b$ 的缩放单项式均值为 $\prod b_i^{k_i}$ 乘一个符号单项式均值，非负且逐坐标非降，所以 (2) 推出 (3)。

## 二　上尾比与任意非降乘子

先证明对固定 $a\ge0$，$\alpha<\theta$，
$$
     x\longmapsto
       \frac{\int_x^{\sqrt\theta} W_{\theta,a}(b)\,db}
            {\int_x^{\sqrt\alpha} W_{\alpha,a}(b)\,db}
             \quad\text{在 }[0,\sqrt\alpha)\text{ 非降}.              \tag{5}
$$
这是危险率序。它比单纯的随机序强，允许两个基权同时乘任意公共的非负非降函数 $L$ 后归一化，仍保留随机序。确实记基权上尾为 $S_j(x)$，$j=1,2$ 对应小、大参数。加权上尾为 $L(x)S_j(x)+\int_{(x,\infty)}S_j\,dL$（取右连续版本）。由 (5)，大参数加权上尾至少为小参数的 $S_2(x)/S_1(x)$ 倍。并且 $W_2(x)/S_2(x)\le W_1(x)/S_1(x)$，故加权后的危险率也同向比较，积分即得结论。只需用到有界严格正连续乘子。

### 零点与内部得分

令 $f_k=(\log\Phi_k)'$。在 $0\le b<\sqrt t$ 记 $D(b)=\partial_t\log W_{t,a}(b)$，$D_*$ 为全积分的对数导数。直接做单点球面积分，
$$
        \int_0^{\sqrt t}W_{t,a}(b)\,db
                       =C_N t^{p+1/2}\Phi_N(at).
$$
因而 $D(0)\le D_*$ 等价于
$$
              x(f_{N-1}(x)-f_N(x))\le\tfrac12,\qquad x=at.
$$
事实上对任意 $k\ge2$，$f_k'=1-(k-1)f_k/x-f_k^2$，由单坐标分部积分得到。令 $w=x(f_k-f_{k+1})$，则
$$
       w'=(2-k)w/x+f_{k+1}-(f_k+f_{k+1})w .
$$
从 $w(0)=0$ 出发，首次到达 $1/2$ 时右侧严格负，矛盾。这里取 $k=N-1$，三分量恰好仍在范围内。

### 得分至多先降后升

$a=0$ 时 $D=p/(t-b^2)$，结论直接。以下 $a>0$。令 $s=at,\ z=a^2t(t-b^2)$，$R_k(z)=f_k(\sqrt z)/\sqrt z$。则
$$
              tD(b)=p s^2/z+\tfrac12(s^2+z)R_{N-1}(z).             \tag{6}
$$
$R_k$ 是具有非负系数的常数和简单分式 $\sum_\ell c_\ell/(z+\lambda_\ell)$ 的局部一致极限，$c_\ell,\lambda_\ell>0$。这里给出验证。按球面偶矩展开有
$$
                       R_k(z)=1/(k+z R_{k+2}(z)).
$$
在大指标 $K$ 用常数 $1/K$ 截断，再逐级返回。若 $R$ 是上述有限形式，$k+zR(z)$ 在各负极点之间严格递增，因各导数项为 $c_\ell\lambda_\ell/(z+\lambda_\ell)^2$，另加非负常数。每个极点从左到右由正无穷跳到负无穷，零点都在负实轴且简单（最左区间仅当常数项给正斜率时有一根）。按分母次数这些已是全部零点。因此取倒数后部分分式仍有正留数，常数项非负。常数情形直接成立。在 $0\le z\le B$，每一级误差放大至多 $B/k^2$，实际尾和截断值都在 $[0,1/K]$，故有一致收敛。

对有限近似，(6) 右边关于 $z$ 的导数是非负常数加上
$$
      -p s^2/z^2+\tfrac12\sum_\ell
                         c_\ell\frac{\lambda_\ell-s^2}{(z+\lambda_\ell)^2}.
$$
所有负项的极点参数都小于正项的参数。乘以 $(z+s^2)^2$ 后每项均非降，故导数至多从负变正一次。这给出先降后升的形状，允许一段为空。$z$ 随 $b$ 反向变化也保持这种形状。取极限时用任意三点的中值至多为两端最大值，得真实 $D$ 同样具有该性质。

### 从得分到上尾

记 $D_x^*=\partial_t\log\int_x^{\sqrt t} W_{t,a}(b)\,db$。若 $x$ 在下降段，$[0,x]$ 上 $D\le D(0)\le D_*$，因此 $D_x^*\ge D_*\ge D(x)$。若 $x$ 在上升段，$[x,\sqrt t)$ 上 $D\ge D(x)$，所以也有 $D_x^*\ge D(x)$。$p=0$ 时移动右端点还给一项非负的导数贡献，不能漏掉。$p>0$ 时端点项为零，导数可积。由此
$$
 \partial_t \log\frac{W_{t,a}(x)}{\int_x^{\sqrt t}W_{t,a}(b)\,db}
                      =D(x)-D_x^*\le0 ,
$$
积分即 (5)。此处允许密度的对数导数在零点附近下降，不能直接假定似然比序。

## 三　逐点替换

先保持 $a$ 不变，逐点把 $W_{\alpha,a_i}$ 改成 $W_{\theta,a_i}$。在所改点上，积分其余变量后乘子是 $e^{d_i b^2/2}$ 乘其余基权对 $Z(b)$ 的积分，连续正且非降。由 (5) 得本点边缘随机增加。给定本点，其余坐标律在这一步前后相同，且随本点增加而随机增加，由 $Z$ 的格条件即得。故整个 $b$ 表随机增加。最后逐点降低 $a_i$，此时
$$
 \partial_a\log W_{t,a}(b)=\sqrt{t(t-b^2)}
                     f_{N-1}\!\left(a\sqrt{t(t-b^2)}\right)
$$
随 $b$ 非增。由 FKG 即证 (2)。

## 四　实际记录上的有限体积检验

在三维偶环面取零场，$J_{ij}=1$ 于近邻，体积 $V$，$\bar X=V^{-1}\sum_i X_i$。记
$$
       F_t(a)=t\,\mathbb E_t(\bar X^2\mid a),\qquad
           \eta_t=\mathcal L_t(a).
$$
由 (2)–(3)，$F_t$ 逐坐标非增，且 $F_\theta(a)\ge F_\alpha(a)$。有
$$
                \lim_{V\to\infty}\mathbb E_{\eta_t}F_t
                           =t m_t^2/N,\quad m_t=m_*(t).               \tag{7}
$$
给出全环面读数的理由。把边长 $R$ 小盒平均与全环面平均作差，用周期非零模红外界，其均方至多 $C_t/R$（先取环面趋于无穷的上极限，由可积的三维格林核计算）。再用[小盒极限](../continuity/radius.md)或在[平移遍历分量](../continuity/sphere.md)上取平均，送 $R\to\infty$ 即得。

若 $\alpha$ 有序而 $\theta$ 无序，固定 $0<z<\alpha m_\alpha^2/N$，则 $E_z=\{a:F_\alpha(a)\ge z\}$ 的原概率有一致正下界。定义
$$
  E_z^\epsilon=\left\{a':\exists a\in E_z,\
         \frac1V\sum_i(a'_i-a_i)_+\le\epsilon\right\}.
$$
不对 $a_i$ 设上界。则存在 $\epsilon,c>0$ 使
$$
                          \eta_\theta(E_z^\epsilon)\le e^{-cV}.       \tag{8}
$$
事实上只须取见证 $\widehat a_i=\min(a_i,a'_i)$，因 $F_\alpha$ 非增，故 $\widehat a\in E_z$，而 $F_\theta(\widehat a)\ge z$。由 $\bar X^2\le1$ 和符号反转，在记录 $\widehat a$ 下 $\bar X\ge\sqrt{z/(2\theta)}$ 的条件概率有固定正下界。由 (4) 及 $\log\Phi_{N-1}$ 一 Lipschitz，在 $a'$ 下此概率至少再乘 $e^{-2\theta\epsilon V}$。原目标自旋律中该磁化事件概率至多 $e^{-c_0V}$，用 $p_\theta'(0+)=0$ 选充分小正场作指数估计。取 $2\theta\epsilon<c_0$ 即得 (8)。

这张记录由独立边噪声和真实横向自旋产生。相对[偶点记录](record.md)，现在只需每个点一个非负数，温度比较也无需识别两种方向相反的记录。代价是 (2) 中的不利方向没有先给固定的逐点余量。(8) 说的是整个记录事件，不能由逐个 $a_i$ 的边缘比较推出或否定。
