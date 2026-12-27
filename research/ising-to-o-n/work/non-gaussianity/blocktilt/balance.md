# 一根弱远腿接内端真二荷的系数

**研究推导，待复核。** 取[逐点导数](derivative.md#结论)的零场模型、取态及取限次序。此处 $N=3,4$，内端 $r$ 另有可积二荷纪录
$$
          b_l\le C(r/l)^\sigma b_r\quad(1\le l\le r),
                             \qquad 1<\sigma<3/2 .
$$
外端 $s$ 仍只需宽纪录，$r/s\to0$。不要求内核牛顿、磁振幅匹配或 $d_s/d_r$ 有正底。

## 结论

令 $a$ 为 $|a|\asymp s$ 的任意远点，$V=\sqrt{g_r}\,z_a/G(0,a)$。对固定有界内区 $D$，给定非负内概率窗 $u$，格点高度 $O(r^{-3})$，支在与 $D$ 有正间隙的固定有界区。则
$$
 \boxed{\qquad
      \frac1{r^3}\sum_{i/r\in D}
         \left|\frac{\pi[V H_i S(u)]}{\alpha K(i,u)}-2\right|\to0,
                 \quad H_i=\frac{\bar z_i^2}{b_r},\quad
                        \alpha=\frac1{\sqrt2}.
        \qquad}                                                      \tag{1}
$$
由[普通桥一次切口 (2)](../tensor/cut.md#原格点恒等式)，这是单弱桥在内盒的一访常数，允许在 $D$ 上测试随格距改变的有界格点权。以往[牛顿平台的弱端式 (2)](../arrival/ratio.md#单远腿的系数)需普通磁振幅匹配。这里未把 (1) 的平均直接改为单个 $i$ 上的一致式。

## 实际角 Gram

给同号的两枚负标签 $T$，允许两格点重合及乘任意非负定标常数。对这些表有实正半定矩阵
$$
      M(T,S)=\pi[T\overline S]\ \pi[V\, T S\,e^{S(u)}] .            \tag{2}
$$
右端的 $S(u)$ 始终表[逐点导数](derivative.md)中的普通正荷源，与行列标签 $S$ 区分。确实指数只取三次项，按非负权逐点展开，一枚远腿和三枚普通正腿分成两组各两枚，用[真腿 Gram (5)](../../xy-cft/endpoint/angle.md#不损失外腿的真矩版)的中介子矩阵即可。每个标签表的定标在行列上各出现平方，仍保持正半定。

在 $i/r$ 处取
$$
             T_{H,i}=H_i/\alpha,\qquad
             T_{L,i}=\bar S_i\bar S_{i+\ell},\qquad
                    \ell=\lfloor\epsilon r\rfloor e_1 .
$$
$\epsilon>0$ 充分小，平移后仍与 $u$ 有正间隙。令 $h_i=K(i,u)$，$\beta_i$ 表 (1) 绝对值中的比。先固定 $\epsilon$，在 $i,i+\ell,j,j+\ell$ 的不同中心保持宏观间隙处，[导数分解 (1)](derivative.md#结论)给
$$
        \pi[V T_{A,i} T_{B,j} e^{S(u)}]
                   =R_{A,i} Q_{B,j}+Q_{A,i} R_{B,j}+o(1),
                              \qquad A,B\in\{H,L\},
$$
其中
$$
       (Q_{H,i},R_{H,i})=(h_i^2,\beta_i h_i),\qquad
       (Q_{L,i},R_{L,i})=(h_i h_{i+\ell},h_i+h_{i+\ell}).
$$
第一因子由[分离 Wick 公式](../frame/rigid.md#分离词)给出，正负各两条普通边的两种配对，$H$ 的两个位置均为自身中心。令 $\epsilon\downarrow0$ 时，固定宏观间隙下这两种配对的和均趋 $2\mathcal G(x-y)^2$，$x=i/r,y=j/r$。$h_i$ 在平移 $\ell$ 下亦只改变 $o(1)$，先格距后 $\epsilon$ 取限。

## 接触代价

(2) 的第二因子在这两种表上都一致有界，即使点位重合，见[逐项界 (3)](derivative.md#逐项界)及其后的负标签分组。第一因子的 $H,H$ 情形用 $b_l$ 的纪录及反射轴值上界，得
$$
       |\pi[T_{H,i}\overline T_{H,j}]|
                 \lesssim \left(\frac{r}{1+|i-j|_\infty}\right)^{2\sigma}
$$
于固定内盒。$L,L$ 情形用普通四标签上界，每份配对用两边各自平方上控，仍只付此核的有限个平移。$H,L$ 情形在固定 $\epsilon$ 时，以三个中心的最小距 $d$（下截一，上截 $r$）用[分离逐腿权](../twoplane/envelope.md#分离多点)，即双荷付 $C(r/d)^\sigma$，两枚普通各付 $C(r/d)^{\sigma/2}$。具体地，在[普通增长 (1)](../twoplane/regular.md#结论)中取 $\rho>3/2$，其 $B(l)\le (r/l)^\sigma b_r$，故 $d_r\lesssim B(l)/g_l$ 给普通核同一 $\sigma$ 次幂上界。故在固定 $\epsilon$ 后可去掉彼此逼近的点。每一处二进求和的幂为 $3-2\sigma>0$。

随后让 $\epsilon\downarrow0$ 时，只须处理已取得的分离 Wick 极限。两份配对用核平方上控，$\mathcal G^2$ 局部可积，故近平移对角的费用一致趋零。这给出以下积分式的误差一致性。全程可乘任意格点高度有界的权，不需先令这些权逐点收敛。

## 两种标签之差

令 $n=r^3$。把 $M$ 当作半内积，在形式标签空间置
$$
          X_v=\frac1n\sum_{i/r\in D}v_i(T_{H,i}-T_{L,i}),\qquad
          Y_w=\frac1n\sum_j w_j T_{L,j}.
$$
$v_i$ 为任意绝对值至多一的表，$w_j$ 取另一座与 $D$ 和 $u$ 均有正间隙的固定实心盒指示。可选此盒使 $h_j$ 亦有正底。上面计算表明在两次极限下
$$
            M(X_v,X_v)\to0,\qquad M(Y_w,Y_w)=O(1).
$$
确实第一因子统一替换成同一核后，第二因子中每项只有一个 $R$，而 $Q$ 在两种标签上相减趋零。两处都取差就全部消去，不需要先知道 $\beta_i$ 的值。由 Cauchy，$M(X_v,Y_w)\to0$。这个交叉项在两次极限中相差趋零于
$$
        \frac{2}{n^2}\sum_{i/r\in D,j}
             v_i w_j\,\mathcal G((i-j)/r)^2
                         (\beta_i-2)h_i h_j^2 .
$$
取 $v_i=\operatorname{sgn}(\beta_i-2)$。两座内盒上的 $h_i,h_j$ 和其间的普通磁核都有统一正底，得到 (1)。最后对远点作概率混合，用三角不等式仍成立。
