# 从一条正场位移分布估计零场局部增压

**研究推导，待复核。** 固定有限 $N\ge3$，三维最近邻各向同性单位球面，$m=0$。沿用[零场局部增压](window.md)的 $B,R,b,L_{\beta,b}(h)$。记 $T_h$ 为齐次场 $hX$ 中一根横轴的二点，$\chi(h)=M(h)/h$。定义
$$
  \theta_h(B)=\frac1{\chi(h)|B|}
      \sum_{i\in B,j\notin B} T_h(j-i),\qquad
  E_h(\epsilon)=\frac1{M(h)}\int_0^{\epsilon h}\chi(s)\,ds.
$$
$E_h$ 的有限性由[未磁化点弱幂](../anisotropy/combine.md)保证。$\theta$ 是从均匀盒内起点按横轴二点位移出盒的概率。它只用一个场强。下面的 $B$ 也可以换成任意有限非空点集，相应地用 $L_B(h)=|B|^{-1}\log\pi_\beta\exp(h\sum_{i\in B}Y_i)$。

## 结论

令 $0<\epsilon\le1/2$，$0<h\le1$。有
$$
   \boxed{\quad
       0\le 1-\frac{L_B(h)}{P_\beta(h)}
            \lesssim
             E_h(\epsilon)+\log(2/\epsilon)
                              \sqrt{\frac{\theta_h(B)}{\epsilon}} .
          \quad}                                                    \tag{1}
$$
对 $N=3,4$ 可以用更强的
$$
                 0\le 1-\frac{L_B(h)}{P_\beta(h)}
                                    \lesssim\theta_h(B) .            \tag{2}
$$
因此若位移概率 $T_h/\chi(h)$ 在除以 $R$ 后紧，且
$$
       \lim_{\epsilon\downarrow0}\limsup_{h\downarrow0}
                           E_h(\epsilon)=0,                         \tag{3}
$$
则[局部增压亏额](window.md#结论) $\Delta=0$。用 (2) 时无需 (3)。这些结论特别适用于正场相关体积 $Q=hM\xi^3$ 在小场有界的情形。确实 $\theta_h(B)\lesssim\min(1,\xi/(bR))$ 由盒与平移盒的交叠给出，$Q$ 有界时 $\xi/R$ 有界。又由[纵向响应不退化](../../../ising-to-o-n/work/continuity/response-volume.md#二有界相关体积迫使纵向响应不退化)，充分小场有 $s M'(s)\ge \alpha M(s)$，$\alpha>0$，故 $E_h(\epsilon)\le\alpha^{-1}\epsilon^\alpha$。所引证明只用同一温度的正场输入，允许任一 $m=0$ 的发散点。可和点直接用 $\chi(s)\to S<\infty$。

## 一个有限集的正场增量

取 $a=\epsilon h$，令 $\mathbb E_a$ 表示齐次场 $a X$ 下的平均。记
$$
        L_{a,B}(h)=|B|^{-1}\log\mathbb E_a e^{h\sum_{i\in B}Y_i}.
$$
沿背景从零走到 $a$，用[同一横向探针 (3)](../../../ising-to-o-n/work/continuity/response-volume.md#一同一探针和两种背景)，
$$
             |L_{a,B}(h)-L_B(h)|\le h\int_0^a\chi(s)\,ds .          \tag{4}
$$
确实两个齐次正场 $s,t$ 的误差至多 $h|s-t|\sqrt{\chi(s)\chi(t)}$，先在正紧区间分割取极限，再用固定有限窗上的零场收敛。这里没有把正场横向核与零场二点作逐项比较。

现在对 $0\le s\le1$ 同时考察
$$
      H_i=a X+sh\mathbf1_B(i)Y,\qquad
      H_i^*=a X+shY,\qquad k=|H_i^*|=h\sqrt{\epsilon^2+s^2}.
$$
令 $m_i,m_i^*$ 为两个向量均值，置 $D=|B|^{-1}\sum_{i\in B}|m_i-m_i^*|$。两种场都在 $X,Y$ 平面中，尚有一根空轴。用[两端比较 (2)](../../../ising-to-o-n/work/continuity/probe-field.md#一只留一个方向的两端比较)，再作 Cauchy，
$$
   D^2 \le (sh)^2
       \left(\frac1{|B|}\sum_{i\in B,j\notin B}K_H(i,j)\right)
       \left(\frac1{|B|}\sum_{i\in B,j\notin B}T_k(j-i)\right).
$$
这里 $K_H$ 是空轴二点。第一括号至多 $(D+M(k))/a$，因为每一点的 $X$ 坐标均有 $a\sum_j K_H(i,j)=X\cdot m_i$。可先在周期盒上完成这一步，正场体极限只需对齐次场作收敛，另加局部倾斜。第二括号等于
$$
   |B|^{-1}\int|\widehat{\mathbf1_B}(q)|^2
                     (\chi(k)-\widehat T_k(q))\,\frac{d^3q}{(2\pi)^3}.
$$
由[横向射线谱](../rootwave/window.md#从零频到场决定的格频)，括号中的谱差是 $(k^2+u)^{-2}$ 对非负测度的积分。故可换成 $h$ 的谱差乘以 $\max(1,(h/k)^4)$。这项比较可在有限周期图先作，使用两张齐次场表。$M(k)\le2 M(h)$，因此
$$
      \frac{D}{M(h)}\lesssim Z(s)+Z(s)^2,\qquad
         Z(s)=\frac{s}{\epsilon^2+s^2}
                         \sqrt{\frac{\theta_h(B)}\epsilon}.        \tag{5}
$$

两份向量均值的 $Y$ 坐标都非负，齐次一份至多 $2M(h)$。故只从下方估计 $L_{a,B}$ 时，(5) 的右端可以换成 $C\min(1,Z(s)+Z(s)^2)\le C'Z(s)$。沿 $s$ 积分，
$$
       L_{a,B}(h)\ge
             P_\beta(\sqrt{a^2+h^2})-P_\beta(a)
           - C hM(h)\sqrt{\theta_h(B)/\epsilon}\log(2/\epsilon).
$$
这里 $P_\beta(a)\le \epsilon h M(h)$，且 $E_h(\epsilon)\ge\epsilon$，因 $\chi$ 不增。和 (4) 合并，用 $hM\le2P$ 及零场反射铺满，得到 (1)。

## 三、四分量的两组场

令 $F(w)$ 表示有限偶周期图中同轴非负源表 $w$ 的总增压。在 $u=h\mathbf1_B$，$v=h\mathbf1_{B^c}$ 时，[两端相对角 (2)](../../../ising-to-o-n/work/ising-ii/vector.md#两端相对角)给
$$
             F(u+v)-F(u)-F(v)
                     \le2\log(2)h^2\sum_{i\in B,j\notin B}T_h(j-i).
$$
单点场反射铺满给 $F(v)\le |B^c|F(u+v)/|\Lambda|$。代入后取体极限即得 (2)。也可以在 (4) 只取 $L_{a,B}\le L_B$ 的方向，但那样不会给出这里的一次幂。此处用了振幅的两组方向模型都可作 Ginibre 比较，目前不能直接给 $N\ge5$。

(1) 把剩余问题分成位移的紧性和更小场强的磁化积分。由一条刚度下界尚不能推出位移的紧性。
