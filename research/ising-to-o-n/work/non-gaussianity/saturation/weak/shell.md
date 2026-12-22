# 末端壳平均的正交关系

**研究推导，待复核。** 在[弱桥的一访与有序二访](pair.md)条件下，取 $N=3,4$ 及[时间增长纪录 (3)](../../twoplane/budget.md#包络和磁化率)的 $p=1+\eta$，$0<\eta<1/2$。取任意紧支于 $D$ 的终点窗，限制到该窗时可直接把 $V(w,f)$ 当分母，无须按小窗再取条件概率。以 $\nu_R$ 表在 $D$ 内去掉终点因子 $f(B)$ 的 $W^{-1}d\mu_{wf}$，即仍以磁窗单位对真实终点 $B$ 计数。这是有限测度。对所需紧子集和时间测度 $L$ 同取联合聚点 $\nu$。

有
$$
 \boxed{\qquad h,\lambda\ll dx,\qquad
      \tfrac12 h\le \lambda/\alpha\le h \quad\text{在 }D. \qquad}   \tag{1}
$$
对每个聚点，可取后文的终点壳平均 $Z\ge0$，满足
$$
 \begin{aligned}
       \int l(B) Z\,d\nu
          &=\int l(B) Z^2\,d\nu=\int l\,d\lambda/\alpha ,\\
       \int l(B)L(\phi)(1-Z)\,d\nu&=0 .
 \end{aligned}                                                       \tag{2}
$$
其中 $l,\phi$ 为紧支于 $D$ 的连续实窗。因而缺少的端点总量就是均方误差 $\int l(B)(1-Z)^2\,d\nu$。单凭 (2) 未断言 $Z$ 为指示函数。

## 绝对连续性

在紧区内取三枚时间。先要求它们的两两间距至少为 $\epsilon>0$。按[奇数枚切口的分格论证](../../twoplane/weak.md#分格自洽)，位置积分受有限种平面词的积分上控。标记位置按 $R^{-3}$ 计数时，每一个词除以 $W$ 都有[分离上界 (1)](bound.md#分离位置估计)。因此三位置都落在确定性格点集 $A$ 的分离项上界为
$$
                          C_\epsilon (|A|/R^3)^2 .
$$
确实在 $1+\sum_i J_R(x_i)$ 中只有一项需要放开位置限制。非分离项先按总时间平方乘 $\epsilon$ 级最大胞时间估计，用[最大胞时间和总时间高矩](extra.md#一致性与高矩)即得其上极限随 $\epsilon\downarrow0$ 消失。故 $|A|/R^3\to0$ 时 $\int L(A)^3\,d\nu_R\to0$。同一证明可把普通终端放回 $f$。再用 Hölder，因 $p_f$ 在紧区有正下界，可知 $\lambda$ 绝对连续，继而由[一访下界](pair.md#第一枚标记)得 $h$ 绝对连续。这里未要求 $w$ 位于某张分离面以外。

## 取壳

沿[可用的壳](../../radius/signal.md#可用的壳)取二进 $s\downarrow0$。具体地固定 $\rho=3-p<\rho'<3$，在 $s\le t$ 中最大化 $s^{\rho'}\sqrt{K(s)}$，再取 $t\downarrow0$。取支于 $1<|z|_2<2$ 的非负径向光滑概率密度 $\varphi$，记
$$
   \varphi_s(z)=s^{-3}\varphi(z/s),\qquad
   I_s=\int \varphi_s G,\qquad
   Z_s=\frac{L(\varphi_s(\cdot-B))}{\alpha I_s}.
$$
取所用 $B$ 的紧区后，所有这些壳都在 $D$ 内。所引取壳证明的比较只涉及原图 $G,K$、合格性和平滑矩，此处逐项可用。特别
$$
      I_s\asymp G(s)\gtrsim s^{-1},\qquad
        \sup_z\frac{(G*\varphi_s)(z)}{I_s}\lesssim1,\qquad
      \sup_s\int |l(B)| Z_s^j\,d\nu<\infty                           \tag{3}
$$
对每个固定 $j$ 成立。最后一式在格点直接用[任意分量弱腿 (1)](../../twoplane/weak.md)于直径 $O(sR)$ 的胞，把终点分胞后只用加厚胞的实际外腿和。加厚胞重叠有限，且 $f$ 在稍大区域有正下界。时间单位之比 $m(sR)/(s^3 m_R I_s)$ 先固定 $s$ 取上极限为 $O(1)$，因为 $sR$ 按 $\rho'$ 合格且 $\sqrt{K(s)}\lesssim G(s)$。

## 只有壳标记靠后的一项留下

按[一访和二访 (1)](pair.md)读 $L$ 与真实终端的联合矩，得
$$
      \int l(B) Z_s\,d\nu\longrightarrow \alpha^{-1}\int l\,d\lambda .
$$
这是 $\varphi_s G/I_s$ 的近似恒等式。再有
$$
     \int l(B)L(\phi)Z_s\,d\nu
         \longrightarrow
       \int\lambda(dx)\,\phi(x)\!\int G(x-b)l(b)\,db
         =\int l(B)L(\phi)\,d\nu .                                   \tag{4}
$$
壳标记靠后时，先把终点与壳标记积分，用相同近似恒等式后再用 $G$ 局部可积。壳标记靠前时，其贡献的绝对值至多为
$$
    C\int \lambda(dx)\int |\phi(y)|G(x-y)
                             \frac{(G*\varphi_s)(x-y)}{I_s}\,dy .
$$
用 (3)，分式在 $x\ne y$ 时趋零，右端遂趋零。这里同一次停留中的两次切分在格点按两个时间单纯形计，极限无同点质量。

固定任一外壳 $r$，在 (4) 把 $l(B)\phi(y)$ 换为 $l(B)\varphi_r(y-B)/(\alpha I_r)$，连续乘积逼近或同一证明都可。于是 $\int l(B)Z_r Z_s\,d\nu\to\int l(B)Z_r\,d\nu$。按可数紧区穷竭和可数稠密非负窗，依次选壳使每个新壳与此前有限个壳的交叉矩误差至多 $2^{-j}$。由 (3) 和一次矩极限，这些 $Z_s$ 的算术平均在每个局部二阶均方中是 Cauchy 列，极限 $Z$ 满足 (2)。特别取 $l\ge0$ 计算 $\int l(B)(1-Z)^2\,d\nu$ 即得 (1)。

由 (2) 可知 $Z\ge1$ 或 $Z\le1$ 且严格正，任一条件都足以推出 $Z=1$。若只知 $Z$ 一致有正下界，则还不能这样作，因为 (4) 的极限中尚不能把 $L(\phi)$ 换成任意非线性读数。
