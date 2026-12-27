# 实际单列 Hessian 中，任一非负平方窗的任意一元函数都有一致二阶余量

**研究推导，待复核。** 用[单列平方公式](column.md#只读一根轴)的真实零场 $N=d+1$ 维图，$d\ge2$。列为 $z,U$，$K_{ij}=E[T_i T_j\mid z]$，$T$ 为 $U$ 第一列。任给非零 $a_i\ge0$，取
$$
            t=\sum_i a_i z_i^2,\qquad
            m=\frac1N\sum_i a_i,\qquad \lambda=\frac{2N}{d}.
$$
对任意实光滑一元 $H$，置 $\psi(z)=H(t)$，不要求其凸性、单调性或导数的符号。

## 结论

有
$$
           \boxed{\quad
                \|\widetilde L\psi\|_2^2
                       \le \frac{3(d+2)}d \|L\psi\|_2^2 .
               \quad}                                               \tag{1}
$$
若 $d\le4$，常数可改为 $(d+2)/d$。全图体积、耦合和窗的大小均不进入常数。任意实线性项 $H(t)$ 时两边范数本来就相等。这一类 Hessian 中，二次微分产生的对角系数与外积系数可以相反，不能仅用系数非负来证明。

## 对角项不必作绝对值估计

令 $v_i=a_i z_i$，
$$
          b=4v^{\mathsf T}K v,\qquad
                \widetilde b=\frac4d|U^{\mathsf T}v|^2 .
$$
由 $K_{ii}=(1-z_i^2)/d$，
$$
     L\psi=\lambda(t-m)H'(t)-bH''(t),\qquad
     \widetilde L\psi=\lambda(t-m)H'(t)-\widetilde b H''(t).
$$
两算子在 $t$ 上都恰为 $\lambda(t-m)$。对 $\lambda(t-m)H'(t)^2$ 及 $t$ 用[真实分部](column.md#只读一根轴)，利用 $E[\widetilde b\mid z]=b$，得到
$$
   \boxed{\begin{aligned}
       \|L\psi\|_2^2&=\lambda E[b H'(t)^2]+E[b^2 H''(t)^2],\\
       \|\widetilde L\psi\|_2^2
              &=\lambda E[b H'(t)^2]+E[\widetilde b^2 H''(t)^2].
          \end{aligned}}                                           \tag{2}
$$
事实上
$\lambda E[(t-m)^2H'^2]=E[b(H'^2+2(t-m)H'H'')]$
正好消去交叉项，不需要 $b$ 仅由 $t$ 决定。这个步骤是对角和外积同来自一元函数时才有的消去。

## 冻结绝对值后再平均符号

给出 $|z|$，其符号按铁磁 Ising 抽取，与隐藏角图独立。按 Ising 开边表示再给出开边簇，簇号 $\varepsilon_C$ 独立公平。写
$$
             T_C=\sum_{i\in C}a_i |z_i|T_i,\qquad
                 k_C=E[T_C^2\mid |z|].
$$
这里给定簇后把 $C$ 作为确定的指标集。由[非负窗的单轴四次矩](mean.md#单窗的四阶参数)有 $E T_C^4\le3 k_C^2$，因为隐藏块的长度可乘入非负窗。各处为零的退化项略去。先平均簇号再用 Cauchy，
$$
     E[(v^{\mathsf T}T)^4\mid |z|,\text{簇}]
         \le 3 E\Big(\sum_C T_C^2\Big)^2
         \le 9\Big(\sum_C k_C\Big)^2
         \le 9 E[(v^{\mathsf T}K v)^2\mid |z|,\text{簇}].
$$
末式因先平均簇号的一次读数就是 $\sum k_C$。另一方面隐藏块共同旋转给
$$
           E[|U^{\mathsf T}v|^4\mid z]
                      =\frac{d(d+2)}{3} E[(v^{\mathsf T}T)^4\mid z].
$$
由此 $E[\widetilde b^2\mid |z|]\le3(d+2)E[b^2\mid |z|]/d$。因 $H''(t)$ 不读簇号，与 (2) 合并得 (1)。

若 $d\le4$，可直接在给定 $|z|$ 后使用[异轴负关联](../../../ising-to-o-n/work/os/vector/cluster.md#常数-1-的范围)。对每个 $i,j,k,l$，
$$
            E[T_iT_j Y_k Y_l\mid |z|]\le K_{ij}K_{kl},
$$
$Y$ 是隐藏块第二列。乘以 $a_i|z_i|\cdots a_l|z_l|$ 及四个 Ising 符号的非负条件矩，求和得
$$
             E[(v^{\mathsf T}T)^2(v^{\mathsf T}Y)^2\mid |z|]
                          \le E[(v^{\mathsf T}K v)^2\mid |z|].
$$
左边等于相应的四次矩除以三，给改进常数。

## 适用边界

(1) 是真实单列算子在指定测试上的比较，不能自动将其像当成全部中心化平方可积函数。即使只读 $t$，$L\psi$ 中的 $b$ 仍读整张 $z$。如果再将 $L\psi$ 投影到 $t$，(2) 第一行末项会把 $b^2$ 换成 $E[b\mid t]^2$。本页没有在每个 $t$ 上比较这两项，也没有对许多个不同窗的一元函数先相加再使用 (1)。
