# 任意分量数下的弱场幂次下界

研究推导，待复核。沿用[反向前缀](charge.md)的记号。三维最近邻各向同性铁磁球面，$N\ge2$，$\beta\in\mathcal D_N$。沿 $X$ 方向加齐次场 $h>0$，$Y$ 为另一根轴，设
$$
  c_k(h)=\langle(X_0+\mathrm iY_0)^k\rangle_h,\qquad M=c_1.
$$
则在 $0<h\le1$ 有
$$
 \boxed{\begin{aligned}
       M^2c_2 c_3 c_4&\ge c h^5,\\
       M&\ge c h^{5/11},\\
       c_2&\ge c h^{5/6}M^{1/6},\\
       c_3&\ge c h^{5/3}M^{-2/3}.
 \end{aligned}}                                                       \tag{1}
$$
常数在逆温正紧区间上一致，可依赖 $N$。这里把[二至四次谐波下界](../anisotropy/harmonic.md)推广到全部 $N$，只需在条件平面上做逐点削弱。先在当前场强上微分，平均时多出来的是一个符号有利的方差。无需比较两种场强下整张平面半径表的分布。

## 有限图的微分式

设图有限简单，度至多 $D$，各向同性耦合 $J_{ij}\in[0,L]$。允许非负场 $h b_i X_i$，$0\le b_i\le1$。写
$$
 c_k(i)=\langle(X_i+\mathrm iY_i)^k\rangle,\qquad
 B(h)=\sum_i b_i c_1(i).
$$
则有
$$
     B(h)-h B'(h)
       \le \frac C h \sum_i c_3(i)^{4/5}c_4(i)^{1/5}.                 \tag{2}
$$
常数只依赖 $D,L,N$。以下先做 $N=2$。

### 角模型的局部导数

用 $p_i\in[0,1]$ 把边强和场强改成 $p_i p_jJ_{ij}$ 和 $h p_i b_i$。写 $z_i=X_i+\mathrm iY_i$，
$$
   a_{ij}(p)=\langle z_i z_j\rangle_p,\quad
   a_i(p)=a_{ii}(p),\quad m_i(p)=\langle X_i\rangle_p.
$$
这里的各量都在当前场强 $h$。有
$$
 \begin{aligned}
   0\le h\partial_h m_i(p)&\le m_i(p),\\
   0\le h\partial_h\langle s_i\cdot s_j\rangle_p
                       &\le h\partial_h a_{ij}(p)\le 2a_{ij}(p).
 \end{aligned}                                                       \tag{3}
$$
确实，沿 $h$ 增大普通点积及第一色均值均不减，由 Ginibre。横向二点 $\langle Y_i Y_j\rangle_p$ 不增，可用[横向比较](../../../ising-to-o-n/work/lee/response.md)，或固定第一色绝对值，场增强使其整表随机增大，而第二色符号二点及振幅都不增。点积与 $a_{ij}$ 相差两倍横向二点，故得中间比较。

为证上界，令 $P$ 是 $z$ 变量的次数 $k$ 单项式，给各点角同时加同一角度并在零处微分，得到
$$
      \mathrm i h\sum_x p_x b_x\langle P Y_x\rangle_p
                                      =-k\langle P\rangle_p.
$$
因此
$$
  h\partial_h\langle P\rangle_p
   = k\langle P\rangle_p+
         h\sum_x p_xb_x
          \big[\langle P z_x\rangle_p-
                          \langle P\rangle_p m_x(p)\big]
   \le k\langle P\rangle_p .
$$
最后一步可以直接用[齐次稳定的同号比较](../anisotropy/harmonic.md#改变场强的两个界)，即按 $P$ 中的同号标签逐个求导后，$z_x$ 的对数导数不增。也可在圆周实配对展开中先沿 $z_x$ 走到场腿。碰到另一同号外腿时收缩内积为零。沿路消去的配对留下半径削弱，余图中 $P$ 的归一读数带额外不超过一的端点半径，且由 Ginibre 不超过原读数。删去 $P$ 后所有路径之和正是 $m_x(p)$。分别用于 $z_i,z_i z_j$ 得 (3)。

### 微分后的路径传播

置 $p'=p^{i,u}$ 为仅将 $p_i$ 乘 $\sqrt u$ 的新表，$R_h=Z(p',h)/Z(p,h)$。如[局部度数估计 (7)](charge.md#有限荷下的局部度数)，
$$
   h p_i b_i m_i(p)+\sum_j J_{ij}p_i p_j a_{ij}(p)\le C a_i(p).       \tag{4}
$$
该估计在 $N=2$ 的证明相同，省去第二块即可。亦即在角荷二的图上求普通度数的一阶矩，场腿可视为接到同一鬼点的边。将 (3) 沿 $p_i$ 的削弱线段积分，段内各读数由 Ginibre 至多为起点读数，得到
$$
                 0\le -h\partial_h R_h\le C a_i(p) R_h.             \tag{5}
$$
这里对场项微分时还有 $h b_i m_i$，已由 (4) 吸收。

写
$$
    (\mathcal L F)(p,i)=
       \tfrac12\sum_j J_{ij}p_i p_j\int_0^1 R_h F(p',j)\,du.
$$
由圆盘散度定理或直接对第一枚外腿配对，有
$$
       m_i(p)=\frac{p_i}2\int_0^1 R_h
             \big[h b_i+\sum_j J_{ij}p_j m_j(p')\big]\,du .
$$
令 $D_i(p)=m_i(p)-h\partial_h m_i(p)$，求导并用 (5)，得
$$
               D_i(p)\le C a_i(p)m_i(p)+(\mathcal L D)(p,i).
$$
逐次传播。固定有限图时余项消失，由[路径迭代](charge.md#正场削弱)中各出发点的阶乘界即得。置
$$
    \mathcal Q_i(F)=h\sum_x b_x\sum_{n\ge0}
         \big(\mathcal L^n[\mathbf1_{\{\cdot=i\}} F]\big)(\mathbf1,x).
$$
[反向前缀 (8)](charge.md#反向前缀)在 $N=2$ 及当前非齐次场上仍给
$$
               \mathcal Q_i(c_k(p,i))\le C_k c_{k+1}(i).
$$
确实各点的球面分母在 $N=2$ 时也适用，反向后终点 $x$ 的新场腿由 $h b_x$ 支付。若某项场为零，对应终点也就没有贡献。

角模型的[二次幂比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)给 $a_i\ge m_i^4$ 及 $c_3(p,i)\ge a_i^2 m_i\ge a_i m_i^5$。故
$$
     \sum_i b_i D_i(\mathbf1)
       \le \frac C h\sum_i \mathcal Q_i(a_i m_i)
       \le \frac C h\sum_i
                  \mathcal Q_i(a_i)^{4/5}\mathcal Q_i(c_3(p,i))^{1/5}.
$$
这证明了 (2) 的角模型版本，允许耦合及场的系数没有正下界。

### 在当前场强下平均

现在 $N\ge3$。给定 $r_i=\sqrt{X_i^2+Y_i^2}$ 的整张表，余下的圆周模型有耦合 $J_{ij}r_i r_j$，场系数 $b_i r_i$。以 $B_r(h)$ 表示此条件问题中的 $B$，以 $C_k(r,i)$ 表示单位圆上的 $k$ 次谐波期望。令 $\lambda_h$ 为当前场强下的半径律。则
$$
 \begin{aligned}
       B(h)&=\lambda_h B_r(h),\\
       B'(h)&=\lambda_h B_r'(h)+\operatorname{Var}_{\lambda_h} B_r(h),\\
       c_k(i)&=\lambda_h\big(r_i^k C_k(r,i)\big).
 \end{aligned}
$$
第二式是全方差公式，因 $B'$ 是全场读数 $\sum_i b_i X_i$ 的方差，条件模型中 $B_r'$ 是同一读数的条件方差。

对每个 $k=3,4$，$C_k(r,i)$ 非负且随单个 $r_i$ 不减，由 Ginibre。给定其它所有半径，$r_i\ge1/2$ 的概率有统一正下界，因为改变该点半径只涉及有界多项有界作用。因此
$$
               \lambda_h C_k(r,i)\le C c_k(i).
$$
这里先按 $r_i$ 这一个坐标用同向单调函数的非负协方差。故舍掉负的方差项，用条件角模型的 (2)，再用 Hölder，得到全部分量数的 (2)。

## 周期盒与二分

取齐次场，齐次逆温及周期边界，(2) 除以体积得
$$
       M(h)-h M'(h)\le C h^{-1}c_3(h)^{4/5}c_4(h)^{1/5}.
$$
按[同号比值的场强比较 (3)](../anisotropy/harmonic.md#改变场强的两个界)，在 $h/2\le t\le h$ 有 $c_k(t)\le2^k c_k(h)$。故
$$
  2M(h/2)-M(h)
     = h\int_{h/2}^h\frac{M(t)-t M'(t)}{t^2}\,dt
     \le C h^{-1} c_3(h)^{4/5} c_4(h)^{1/5}.
$$
这是[谐波下界的二分论证 (4)](../anisotropy/harmonic.md#允许第三四个比值上升)所需的全部微分输入，其余同号比值与三阶符号已对任意 $N\ge2$ 成立。沿该论证的 (5) 至 (6) 及周期极限，即得 (1)。

本页只沿纵场射线微分。若改成对 $uX_i^2$ 的系数微分，平均时出现磁化与平方的条件均值协方差，其符号没有由全方差公式给出。
