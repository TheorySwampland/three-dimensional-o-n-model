# 逐轮选择两侧的能量动量

**研究推导，待复核。** 以下有限维不等式把[双侧能量动量的仿射选择](balance.md)用于一串有先后次序的读数。第一侧只须各读数负部的一阶矩小。第二侧只须由前面各轮决定系数时，下一轮的加权均值有下界。

## 读数与结论

固定 $s,t>0,\ s^2+t^2<1$。取一组速度 $v_i$，$1\le i\le n$，如[有限方向的选择](pressure.md#有限方向的仿射选择)，模长等于 $\rho<1$，关于正方形群对称，凸包含半径 $a>\sqrt{s^2+t^2}$ 的闭圆盘。记
$$
          u[w]=u_0+w\cdot u',\qquad
          (D u)_i=u[v_i],\qquad u=(u_0,u')\in\mathbb R^3 .
$$
$L$ 为[同一线性公式](pressure.md#有限方向的仿射选择)给出的左逆，$L D=1$，$(L x)_0$ 为各读数的平均。

存在仅依赖上述数据的有限整数 $N$ 及 Lipschitz 正齐次函数
$$
          A:(\mathbb R^n)^{N+1}\to\mathbb R^3,\qquad
                x=(x^1,\ldots,x^{N+1}),
$$
满足同时平移律
$$
                 A(x+(D u,\ldots,D u))=A(x)+u.                       \tag{1}
$$
若 $x^k_i\ge0$ 全部成立，则
$$
                         A(x)_0\ge s|A(x)'| .                        \tag{2}
$$

对每个 $|w|\le t$，还有 Borel 函数 $q_{ki}$，取值在 $[0,1]$，只用 $w$ 和严格早于第 $k$ 轮的读数，满足
$$
 \boxed{\quad
        \sum_{k,i} q_{ki}(1,v_i)=(1,w),\qquad
              A(x)[w]\le \sum_{k,i}q_{ki}x_i^k .
              \quad}                                                \tag{3}
$$
(3) 对所有 $x$ 成立，包括带负读数的情形。由于 $A$ 为 Lipschitz，对任意 $x$，(2) 的右端最多只须再减去 $C\sum_{k,i}(x_i^k)_-$。

## 单轮的余量

对每个 $z\in\mathbb R^n$，定义凸、凹包络
$$
  l_z(w)=\min_{q\in B(w)} q\cdot z,\qquad
  h_z(w)=\max_{q\in B(w)} q\cdot z,\qquad
  B(w)=\{q_i\ge0:\textstyle\sum_i q_i(1,v_i)=(1,w)\}.
$$
有 Lipschitz 正齐次函数 $\lambda(z)\in\mathbb R^3$，对每个 $u$ 满足 $\lambda(z+D u)=\lambda(z)+u$，且
$$
    \lambda(z)[v]\ge l_z(v)\quad(|v|\le s),\qquad
    \lambda(z)[w]\le h_z(w)\quad(|w|\le t).                           \tag{4}
$$
还可要求对 $z_i\ge0$，$\lambda(z)[v]\ge c\sum_i z_i$ 在 $|v|\le s$ 成立，其中 $c>0$ 固定。

先稍增 $s,t$ 成 $s_1,t_1$ 使 $s_1^2+t_1^2<a^2$。由[两组共重心的比较](balance.md#共用重心的两组凸组合)，在这些半径取一份满足 (4) 的仿射系数 $b$。$h_z-b$ 在 $t_1$ 盘上凹且非负，故在 $t$ 盘至少为
$(1-t/t_1)(h_z(0)-b_0)$。把 $b_0$ 增加这一量的一半。所得仿射系数仍满足原半径的 (4)，且在 $z\ge0$ 时，$b$ 在 $s_1$ 盘非负，故对 $|v|\le s$，新值至少为
$$
      (1-s/s_1)b_0+
            \tfrac12(1-t/t_1)(h_z(0)-b_0)
                         \ge c h_z(0)\ge(c/n)\sum_i z_i .
$$
更一般地，只要先将 $z$ 减去任一 $D u$，上述改动后的系数同减 $u$ 就满足相同结论。这是因为两种包络均加上同一仿射函数，上述增加量不变。

为给出 Lipschitz 选择，只对 $z_*=z-DLz$ 用单位球面上的有限细网及光滑单位分解，再按正齐次延拓并加回 $Lz$。若剩余空间为零则直接用 $Lz$。在单位球面上，各网点使用上面已增加常数的系数。网足够细后，(4) 第二式至多损失 $\epsilon|z_*|$，因 $h$ 对数据有一致 Lipschitz 界。

若 $z\ge0$，把附近某网点按 $|z_*|$ 放大并加回 $D Lz$ 后，各分量都至少为 $-\epsilon|z_*|$。再给各分量同加 $\epsilon|z_*|$，就可逐个使用上一段的严格下界。故单位分解后的系数给出的仿射函数仍至少为 $c'\sum_i z_i-C\epsilon |z_*|$。再将常数项扣除 $\epsilon|z_*|$ 以确保 (4) 第二式。因 $|z_*|\le C\sum_i z_i$，$\epsilon$ 固定充分小，保留一份严格下界。对一般 $z$ 以及任一 $D u\le z$，将此下界用于 $z-D u$，得 $\lambda(z)[v]\ge u[v]$。这些 $u[v]$ 的上确界正是 $l_z(v)$，由有限线性规划对偶即得。完成 (4)。

## 各轮最小值

记 $m_i^k=\min_{1\le j\le k}x_i^j$，再记 $m=m^{N+1}$。对固定 $w$，取 $q^0(w)\in B(w)$，使每个分量至少为一个固定的 $\alpha>0$。可先缩小 $B(w)$ 中待表示的总权，再由 $\{|w|\le t\}$ 严格落在凸包内和均匀平均为零，把剩余加到均匀权上。对 $1\le k\le N$，取 $q^k(w)\in B(w)$ 实现 $h_{m^k}(w)$。这些选择可测，因为只需在由至多三个仿射无关点给出的有限个候选重心中依次选择。

由 (4) 及最低值逐轮下降，
$$
 \begin{aligned}
     \lambda(m^k)[w]
       &\le q^k(w)\cdot x^{k+1}
                                    +\sum_i (m_i^k-m_i^{k+1}),\\
     \lambda(m)[w]
       &\le q^0(w)\cdot x^1-\alpha\sum_i(x_i^1-m_i)
                                    +C_0|m-D Lm| .
 \end{aligned}                                                       \tag{5}
$$
第二式用 $\lambda(m)[w]-q^0(w)\cdot m$ 在 $m$ 为仿射表时恒为零，并对 $m$ 一致 Lipschitz。置 $\theta=(1+\alpha N)^{-1}$，定义
$$
     A(x)=\frac{1-\theta}{N}\sum_{k=1}^{N}\lambda(m^k)
                     +\theta\lambda(m)
                     -\theta C_0 |m-D Lm|\,(1,0,0).
$$
这给出 (1)。在 (5) 以相同系数求和，因 $(1-\theta)/N=\alpha\theta$，最低值下降的全部代价恰好相消，得到 (3)，其中第一轮用 $\theta q^0$，第 $k+1$ 轮用 $(1-\theta)q^k/N$。

若 $x\ge0$，则 $\lambda(m^k)[v]\ge c\sum_i m_i^k\ge c\sum_i m_i$ 对 $|v|\le s$ 成立。最后的扣减至多 $C_1\theta\sum_i m_i$。取固定 $N$ 充分大，得到 (2)。

## 一阶矩形式

例如对一个可积的随机表 $x$ 及随机三元组 $G$，若有 $C$ 使
$$
    \mathbb E(x_i^k)_-\le C,\qquad
          \mathbb E\big[f(x^1,\ldots,x^{k-1})(G[v_i]-x_i^k)\big]\ge-C
$$
对每个 $0\le f\le1$ 的 Borel 函数成立，则
$$
   \mathbb E A(x)_0\ge s|\mathbb E A(x)'|-C' C,\qquad
   \mathbb E (G-A(x))_0\ge t|\mathbb E(G-A(x))'|-C' C .
$$
第一条还可把期望放到欧氏模长之外，即左端可以控制 $s\mathbb E|A(x)'|$。第二条只用了按先前读数选择的各权，没有控制逐个样本的第二侧负部。
