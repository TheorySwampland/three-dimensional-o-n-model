# 再加任意固定数目的无标记桥

**研究推导，待复核。** 取[两臂时间乘积](erase.md)中 $S=\{i,j\}$ 的情形。在 $k$ 条一访新桥以外，还可给末图再挂任意固定数目的普通桥。损失上界不依赖普通桥的条数。并且在指定一对直接接合、只读这对中间桥一次时间的试验上，普通桥的磁配分全部恢复。

## 结论

给定微观交错报告，$p$ 为续走指定两根或把这两根直接接合后的图。$a_{k,n}(p)$ 表在 $p$ 上共表读 $k+n$ 条 $F\to F$，前 $k$ 条各读一次 $L(v)$、后 $n$ 条不加标记的未归一积分。于是
$$
    P_p(h,b)=\langle e^{D+h z_F+b\bar z_F}\rangle_p
       =\sum_{k,n\ge0}\frac{a_{k,n}(p)}{k!n!}\,b^{2k}(hb)^n.
$$
令 $G_0=G(F,F)$，$C=\alpha\int v(G*F)^2>0$，$\mathcal L=L_i(v)L_j(v)$。仍记 $\mu=\mathbb P_S,\ \nu=\mathbb P_A|_S,\ d\lambda_{ij}=d\Lambda_{ij,S}/W_S$，及 $j_{ij}=\int L_{ij}(v)d\lambda_{ij}$。对任意固定 $k,n\ge0$ 有
$$
  \boxed{\begin{aligned}
     \int L_{ij}(v)\,a_{0,n}(p)d\lambda_{ij}
                           &\simeq j_{ij} G_0^n,\\
     \int\mathcal L
             \left|\,\frac{a_{k,n}(p)}{C^kG_0^n}\,d\mu-d\nu\right|
                    &\le \frac{C j_{ij}}{2(k+1)}+o_{\Pr}(1).
    \end{aligned}}                                                    \tag{1}
$$
按既定规则沿途取上确界也可，使用[有限检查表](label.md#推广至整段)选首次越界。

## 改磁场方向

固定 $h=\lambda b$，$\lambda\ge0$。在[角度展开 (2)](direction.md#各自的零方向)和[选择次数的证明](matching.md#用选择次数读热算子)里可以把原指数中的 $b\bar z_F$ 换成 $b(\bar z_F+\lambda z_F)$。每根未匹配臂 $l$ 的因子于是为
$$
                     b\big(1+\theta_l^2(\lambda+2L_l(v))\big).
$$
直接接合的因子不变，末图用 $P_p(\lambda b,b)$。所用磁方向仍在闭锥。空表配分极限是 $e^{(\lambda G_0+C)b^2}$，由[两份磁源的恢复](argument.md#只看正活动腿)给出。

为说明紧性，固定任何角次和 $b$ 的固定次数，路径展开中只多有限条普通 $F\to F$ 桥。可把这些也看成活动起窗为 $F$ 的新标签，再用[任意部分接合积分的界](direction.md#所有系数都紧)，详见[有限格点费用 (4)](coordinate.md#有限格点费用与多项式)的添加说明。于是按原点阶数的交错，所有角系数在复紧集上也紧，除去 $b^r e^{(\lambda G_0+C)b^2}$ 后仍有[多项式极限 (3)](direction.md#交错和选择活动腿)，$r$ 是所列标签数。实际全表的末图可以换成共同高斯值，也由[两份磁源的末图系数](argument.md#只看正活动腿)及两头重读给出。

沿任一取限序列，记归一后的极限多项式为 $Q_B(u,\theta)$，$u=1/b^2$，$B$ 为任意活动子集。其单点值为
$$
             Q_{\{a\}}(u,\theta)
                 =m_a=1+\theta_a^2(\lambda+2l_a),
                  \qquad l_a=\lim\mathbb E_A L_a(v).
$$
由一根零方向只加一阶原点幂及[单臂时间](marker.md#交错以后单臂可以保留一次时间)即得。全表 $u=0$ 的值是这些 $m_a$ 的乘积，因为只剩空匹配，用[实际余时乘积](join.md#未匹配臂的实际时间)。按[选择变量的同号比较](join.md#关于倒场平方的一次系数)，所有子集在 $u=0$ 也都取乘积。

在 $S=\{i,j\}$，次数至多一，一次项由 $b^0$ 系数直接得到。所以
$$
          Q_S=m_i m_j+
             u\big(h_{ij}(\theta_i-\theta_j)^2+
                           2j_{ij}\theta_i^2\theta_j^2\big),
$$
$h_{ij}$ 是未带标记的直接质量极限。取各角均零得到 $\int P_p(h,b)d\mu\simeq e^{G_0 hb+Cb^2}$。取 $\theta_i\theta_j$ 得 $\int P_p(h,b)d\lambda_{ij}\simeq h_{ij}e^{G_0 hb+Cb^2}$。再分别取 $\theta_i^2,\theta_j^2$ 得到各自 $\int L_a(v)P_p(h,b)d\mu\simeq l_a e^{G_0 hb+Cb^2}$。最后取 $\theta_i^2\theta_j^2$，扣掉这些已知项，
$$
      \int L_{ij}(v)P_p(h,b)d\lambda_{ij}
             +2b^2\int\mathcal L P_p(h,b)d\mu
                  \simeq (j_{ij}+2b^2 l_i l_j)e^{G_0 hb+Cb^2}.       \tag{2}
$$
以上对每条 $\lambda$ 射线成立。每个固定 $b$ 次数的系数是 $\lambda$ 的有界次数多项式，故也可以先在有限条非负射线上插值，分别读 $b^2$ 和 $hb$ 的次数。

在 (2) 取 $(hb)^n$ 项且无额外 $b^2$ 即得 (1) 首行。取 $b^{2(k+1)}(hb)^n$ 项，舍去左侧第一份积分的非负系数，得所需总量上界。真实表实际走完 $S$ 后有 $a_{k,n}(p)\simeq C^k G_0^n$，由[另开新桥 (1)](argument.md#结论)可只给其中一部分添加时间。于是按[乘积损失 (2)](erase.md#时间乘积和新增桥)的截断论证，负部质量仍消失，得到 (1) 第二行。
