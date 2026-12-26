# 圆周角余弦的方差响应比

**研究推导，待复核。** 令 $x=\cos\theta$，$\nu(dx)=dx/(\pi\sqrt{1-x^2})$。取 $\mu$ 为 $W(x)\nu(dx)$ 归一化所得，其中 $W$ 为有限个 $1+r x$ 的乘积，$0\le r<1$。记
$$
 m=E_\mu x,\quad y=x-m,\quad V=E_\mu y^2,\qquad
 H_\mu(p)=-\operatorname{Cov}_\mu\left(y^2,\frac{x}{1+p x}\right),
                         \qquad 0<p<1 .
$$
若把 $W$ 乘上 $1+r x$，所得概率记为 $\widetilde\mu$。则
$$
 \boxed{\qquad H_\mu(p)>0,\qquad
          H_{\widetilde\mu}(p)/H_\mu(p)\ \text{随 }p\text{ 不增}.\qquad}       \tag{1}
$$
可迭代任意有限次。$H_\mu(p)$ 在 $1+p x$ 是原权的因子时，就是增大该因子的 $p$ 所产生的方差下降率。下文的一个五阶矩不等式用[有限整数展开](moment.py)证明。

## 三个正交多项式

置
$$
 \alpha=-E_\mu y^3/V,\quad P_1=y,\quad P_2=y^2+\alpha y-V,\quad
 k=E_\mu P_2^2/V,\quad \beta=-E_\mu[yP_2^2]/(kV),\quad
 P_3=(y+\beta)P_2-k y .
$$
它们是 $\mu$ 的首一正交多项式。由[角余弦的第三中心矩](../deficit/terminal.md#相对角的小方差)有 $\alpha\ge0$。写 $g_p=x/(1+p x)$，
$$
 R(p)=-\frac{E_\mu P_2g_p}{E_\mu P_1 g_p},\qquad
 S(p)=-\frac{E_\mu P_3g_p}{E_\mu P_2 g_p}.
$$
两者均严格正且递增。确实，记 $J$ 为乘 $x$ 在标准正交多项式基 $e_0,e_1,\dots$ 上的三对角矩阵，$J_i$ 为保留第 $i$ 号起的压缩。记 $h_i=E_\mu P_i^2$。在 $(1+p x)^{-1}$ 的展开中，系数向量为 $(I+pJ)^{-1}e_0$，尾部方程只在首行接到前一项，接入系数为 $p\sqrt{h_i/h_{i-1}}$。故 $i=2,3$ 的负比值依次为
$$
         \frac{h_i}{h_{i-1}}\,
             e_i^\mathsf T p(I+pJ_i)^{-1}e_i .
$$
这里用了 $p g_p=1-(1+p x)^{-1}$，且 $E_\mu P_1 g_p>0$ 由严格同向性得到。$\|J_i\|\le1$，中间算子的导数为 $(I+pJ_i)^{-2}$，得证。特别地
$$
            H_\mu(p)=E_\mu[P_1g_p]\cdot(\alpha+R(p))>0 .
$$

令 $t=r/(1+rm)$。新密度相对于 $\mu$ 为 $1+ty$，新均值为 $m+tV$，新方差为 $\widetilde V=V-t\alpha V-t^2V^2$。直接展开有
$$
 \begin{aligned}
 (1+ty)[\widetilde V-(y-tV)^2]&=C P_1-D P_2-tP_3,\\
 C&=\alpha+t(2V-k-\alpha^2)-3t^2\alpha V-2t^3V^2,\\
 D&=1-t(\alpha+\beta)-2t^2V .
 \end{aligned}
$$
所以
$$
 \frac{H_{\widetilde\mu}}{H_\mu}
     =D+\frac{C-\alpha D}{\alpha+R}-t\,\frac{R}{\alpha+R}\,S .
$$
只须 $C-\alpha D=t(2V-k+\alpha\beta-t\alpha V-2t^2V^2)\ge0$。因 $\alpha\ge0$ 且 $0\le t\le1/(1+m)$，只须检验最大 $t$。

## 一个五阶矩不等式

把变量改成 $u=(1+x)/2$。下文的 $m,V,\alpha,\beta,k$ 均在 $u$ 上重新定义，因而 $V,k$ 各除以四，$\alpha,\beta$ 各除以二，上一节要检验的最大 $t$ 则变为 $1/m$。令
$$
 Q=E(m-u)^3,\quad A=E(m-u)^4,\quad B=E(m-u)^5 .
$$
将 $2V-k+\alpha\beta-\alpha V/m-2V^2/m^2$ 乘以 $m^2 V^2 k$ 得
$$
 \mathcal P=m^2(QB-A^2+4V^2 A-3V^4-4V Q^2)
                   -(mQ+2V^2)(V A-V^3-Q^2).                         \tag{2}
$$
例如 $k=A/V-V-\alpha^2$，$k\beta=B/V-\alpha(2k+2V+\alpha^2)$。

现在 $W(2u-1)$ 为非负系数多项式，故 $u$ 的律是若干 $\mathrm{Beta}(n+1/2,1/2)$ 的混合，$n$ 为非负整数。其实 (2) 对这些 Beta 律的任意有限混合均非负。以下给出可复现的有限多项式证书。

* 写 $M_j=E u^j$，用 $E(m-u)^l=\sum_{j=0}^l(-1)^j\binom lj m^{l-j}M_j$ 展开，先取 $M_0=1$。合并同类项后每项至多有六个因子，补 $M_0$ 到恰有六个。记相应系数为 $a_{j_1,\dots,j_6}$，指标非降。
* 独立取六份混合指标。对固定值 $n_1,\dots,n_6$，在六个因子与指标间平均全部 $6!$ 个双射。将结果乘上 $6!$ 和每个 $n_i$ 处的共同分母 $\prod_{b=0}^4(2n_i+2b+2)$。所得对称多项式为
  $$
   \sum_{\boldsymbol j}a_{\boldsymbol j}\sum_{\pi\in S_6}
       \prod_{i=1}^6 F_{j_{\pi(i)}}(n_i),\qquad
   F_j(n)=\prod_{0\le b<j}(2n+2b+1)
                  \prod_{j\le b<5}(2n+2b+2).
  $$
  这里直接用了 Beta 积分的矩比。
* 排序使 $0\le n_1\le\dots\le n_6$。按 $i=6,5,\dots,2$ 依次将 $n_i$ 代为 $n_{i-1}+d_i$，最后 $n_1=d_1$。展开后有 $263185$ 个非零系数，最小值为 $634178764800$，常数项为 $35224100536320000000$。计算由 [moment.py](moment.py) 用整数加乘和二项式展开完成，所枚举的是六元多项式的系数，未截断 $n_i$ 的范围。

所有 $d_i$ 非负，除回共同分母后取混合期望即得 (2) 非负，完成 (1)。
