# 两次标度消去双臂终点之间的距离项

**研究推导，待复核。** 假设[长空带的平移不变式 (2)](flat.md#所用的外尺度)的三维最近邻、$N=3,4$、零场、偶周期端点的原温度周期极限、W、真面幂次间隔与同一份有效报告。对无界倍率 $r$ 上的 $s'=\lfloor rs\rfloor$，将[指定一臂的一访](../harmonic/facing.md#结论)的各固定有限项也纳入有效性，按原来的对角取列次序使用。下面只比较这同一张图的两种单位。绝不推进前缀。

## 结论

沿用[共同平移](plain.md#三份相对读数)的单位，$D$ 为单位胞，弱端 $U$ 调到 $V_q(U,F)=1$，另一端 $P$ 调到 $A_D=1$。则沿每个所取共同子列，
$$
  \boxed{\qquad
     h=1,\qquad a=1,\qquad
           Q(x,y)=q_0\quad\text{几乎处处},\qquad 0<q_0\le1/\alpha ,
          \quad\alpha=1/\sqrt2.
       \qquad}                                                      \tag{1}
$$
特别地，按真实两臂质量归一时，两枚终点的对称联合律弱收敛到独立均匀分布。额外常数写作 $\tau=1/\alpha-q_0$。令 $X_{ik}^{\,j}$ 为[两臂时间 (5)](double.md#读一处实际双臂时间)，$x,y,z$ 分别为 $i,j,k$ 的位置，则在每个固定紧盒中
$$
           \frac14 X_{ik}^{\,j}\,d\ell^3
              \ \Longrightarrow\
            \alpha G(x-z)(q_0+\tau/2)\,dx\,dy\,dz .
                                                                    \tag{2}
$$
$X$ 已按 $A_D=1$ 定标，尚未除双臂质量。两次标度本身没有要求 $\tau=0$。

## 近处的对角和远处的平均

记 $\kappa(x-y)=Q(x,y)$。[平移不变式的末步](flat.md#两枚终点一起移动)给一份有限正测度 $\gamma$，可使 $\gamma(\{0\})=0$，满足
$$
     \kappa(t)=q_0+\int (1-\cos(p\cdot t))\,d\gamma(p).
$$
所以当 $r\to\infty$ 时，$\kappa(r(x-y))$ 在局部弱星意义下趋于常数
$$
                  q_\infty=q_0+\|\gamma\| .
$$
这是对 $p\ne0$ 用 Riemann–Lebesgue 和支配收敛。由 $\iint_{D^2}Q>0$ 有 $q_\infty>0$。小球平均的对角值为 $q_0$。而在原尺度的[指定一臂式 (1)–(2)](../harmonic/facing.md#结论)中，$\lambda$ 乘回双臂质量以后为 $2/\alpha$，有
$$
         \frac14 X_{ik}^{\,j}\,d\ell^3
             \ \Longrightarrow\
        \alpha G(x-z)\left[\kappa(x-y)+\tfrac12(1/\alpha-q_0)\right]
                               \,dx\,dy\,dz .                       \tag{3}
$$
这里 $a_s$ 一致可积，故确实可用该页的等号。把终窗扩大到任意固定盒时，将同一盒的双臂质量乘回，两种单位一致。

### 先在固定倍率的盒上读

现改用 $s'$。外腿各乘一份正数，重新要求单臂 $U$ 的单位窗质量与直连一访都为一。因 $h_s,a_s$ 在每个固定盒格点一致趋于一，两乘数的积趋于 $G(r)$，第一根的乘数趋于 $\sqrt{G(r)}$，见[扩大胞换算](flat.md#一枚固定小终窗上的大盒时间)。故在每一固定倍率，先令 $s\to\infty$，有
$$
       h'=a'=1,\qquad Q'(x,y)=\kappa(r(x-y)),\qquad
                    G'(t)=G(rt)/G(r).
$$
由 $X$ 分母中的 $bg$，其密度要乘 $1/G(r)$，各位置按新单位计数。因此 (3) 给
$$
         \frac14 X'_{ik}{}^{j}\,d\ell'^3
          \ \Longrightarrow\
           \alpha G'(x-z)\left[\kappa(r(x-y))+\tfrac12(1/\alpha-q_0)\right]
                                    \,dx\,dy\,dz .                  \tag{4}
$$

### 再让倍率趋于无穷

取所给倍率的子列，使 $G'$ 在非零位移的紧集上收敛到 $\widetilde G$。这可按[分离磁核](../tensor/apply.md#结论)选取，因为 $s'$ 上有统一宽纪录，先在每一倍率取足够晚的 $s$ 即可。对三个分别支在不同高度小盒的固定光滑非负概率窗，用上述弱星极限把 (4) 右侧换为
$$
          \alpha\widetilde G(x-z)
                \left[q_\infty+\tfrac12(1/\alpha-q_0)\right] .
$$

沿同一份对角列重新用一次[指定一臂式](../harmonic/facing.md#结论)。确切地，在第 $n$ 个倍率先选 $s$ 充分大，使 (4) 在这三个窗的积分上误差小于 $1/n$，$h_s',a_s'$ 在新单位胞逐格误差小于 $1/n$，$Q_s'$ 对前 $n$ 枚稠密测试的误差也小于 $1/n$，并保留逐次增多的统一有效性检验。于是新极限的 $Q$ 在整个单位胞上为常数 $q_\infty$，积分有正底，小球对角也为 $q_\infty$。$a_s'$ 一致可积。因此同一个时间积分的系数又是
$$
          \alpha\widetilde G(x-z)
                \left[q_\infty+\tfrac12(1/\alpha-q_\infty)\right] .
$$
因 $\widetilde G>0$，必有 $q_\infty=q_0$。可见 $\gamma=0$，得到 (1)–(2)。

这一步利用了同一读数中同时出现的两份量。仅有两个终点的联合分布时，扩大间隔可以把距离项平均成另一个常数；时间式中的同点系数还必须在两种读法下一致。
