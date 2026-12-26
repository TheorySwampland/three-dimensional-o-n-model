# 两温度的合并定向与 Hermite 次数

**研究推导，待复核。** 有限零场铁磁 XY 图。把[独立披露](../erosion/reveal.md#亲和度)换成每枚编号箭头一个高斯数。此时可以对同一记录上的两个荷作奇偶分解，并用次数矩直接读出一阶、二阶调温响应。这里高斯数标在有向 Taylor 展开的副本上，和[每边标记两个余弦之和](../erosion/gaussian.md)的记录不同。

## 两个定向的共同记录

用[两套方向](euler.md#两套方向)的记号，固定一组底边 $D$ 和 $t>0$，置
$$
     J(z)_e=J_e\exp[-t(1-z)\mathbf1_{e\in D}],\qquad
     Z_p(z)=Z_p(J(z)),\qquad F_p(z)=Z_p(z)/Z_0(z).
$$
下标 $+,-$ 分别指 $z=1,-1$。对无向重数表 $M=(k_e)$ 取参考权 $\omega(M)=\prod_e (J_e/2)^{k_e}/k_e!$。每条 $D$ 中的边对每一枚编号副本 $a$ 取一个标准实高斯 $y_a$，共用乘积律 $\gamma_M$。在 $L^2(\omega\gamma)$ 写
$$
       \Phi_p(M,y)=\frac1{\sqrt{Z_p(1) Z_0(-1)}}
        \sum_{\partial\sigma=p}
           \prod_{a\in D}\exp(\sqrt t\, y_a\sigma_a-t).
$$
求和遍及全部编号副本的定向。在每个固定 $M$ 上，$\mathcal N$ 记高斯 Hermite 总次数算子。若 $p,r$ 在每点模二相同，则
$$
       \boxed{\qquad
       \langle\Phi_p,z^{\mathcal N}\Phi_r\rangle=
         \frac{Z_{(p+r)/2}(z) Z_{(p-r)/2}(-z)}
          {\sqrt{Z_p(1)Z_r(1)}\,Z_0(-1)} .
       \qquad}                                                     \tag{1}
$$
模二不同则内积为零。事实上在 $-1\le z\le1$ 时，用逐坐标相关系数 $z$ 的两组标准高斯取乘积期望即可。两列方向 $\sigma_a,\xi_a$ 贡献 $\exp[-t+t z\sigma_a\xi_a]$，相同则归第一份物理流，强度为 $J(z)$，相反则归第二份，强度为 $J(-z)$。这就给出 (1)。两边对 $z$ 的幂级数绝对收敛于全平面，右侧由有限图直接看出，左侧先对 $p=r$ 用非负系数和右侧的 Taylor 展开，再作 Cauchy 即可。特别 $\|\Phi_p\|=1$。

在 $\Phi_p^2\,d\omega\,d\gamma$ 下，给定 $M,y$ 两列仍独立同律。第二份物理流的方向在两列中相反，给定无向配对后各圈反向不改变两列权的积。因此[条件全变差及协方差行界 (1)、(2)](mixing.md#定向的混合)逐字成立，把条件由 $M$ 换成 $(M,y)$，真空图换成 $J(-1)$ 即可。特别在有支撑的每个 $M$ 上，
$$
   \partial_a\log\Phi_p=\sqrt t\,\mathbb E(\sigma_a\mid M,y),
   \qquad
   \partial_a\partial_b\log\Phi_p
        =t\operatorname{Cov}(\sigma_a,\sigma_b\mid M,y).
$$
对不相交的两条底边 $e,f\in D$，混合二阶导数的绝对值逐副本求和再取期望，至多为
$C t J(-1)_e J(-1)_f\sum_{u\in e,v\in f}G_{J(-1)}(u,v)^2$，不依赖于 $p$。

## 真空以上的次数

以单位向量 $\Psi$ 在各次数上的投影模平方作概率，记均值和方差为 $m_\Psi,v_\Psi$。写 $\mathcal D=\sum_{e\in D}J_e\partial_{J_e}$，$H_p^\pm$ 为在 $J(\pm1)$ 处的 $\mathcal D\log c(p)$。由 (1)，
$$
      \frac{\langle\Phi_p,z^{\mathcal N}\Phi_p\rangle}
           {\langle\Phi_0,z^{\mathcal N}\Phi_0\rangle}
                  =\frac{F_p(z)}{F_p(1)}\qquad(z\in\mathbb R).
$$
在 $z=1$ 连做两次 $z\partial_z$ 对数微分得
$$
 \boxed{\begin{aligned}
       m_{\Phi_p}-m_{\Phi_0}&=tH_p^+,\\
       v_{\Phi_p}-v_{\Phi_0}&=t H_p^+
                   +t^2\mathcal D^2\log c(p)\big|_{J(1)} .
 \end{aligned}}                                                     \tag{2}
$$
真空只支持偶次数。取 $\alpha=F_p(-1)/F_p(1)<1$，则
$\Psi_{\rm o}=(\Phi_p-\Phi_{-p})/\sqrt{2(1-\alpha)}$ 是单位奇向量。其次数生成函数除以真空函数为
$$
          \frac{F_p(z)-F_p(-z)}{F_p(1)-F_p(-1)} .
$$
因而
$$
      \boxed{\quad m_{\Psi_{\rm o}}-m_{\Phi_0}
              =t\,\frac{H_p^++\alpha H_p^-}{1-\alpha} .\quad}       \tag{3}
$$

若存在[假设温带](../solid/onset.md#结论)，在其 (1) 中取 $p=x-y$ 及整份子层 $D$。固定 $t>0$，由 (2) 必有
$$
          \frac{v_{\Phi_0}-v_{\Phi_p}}
               {(m_{\Phi_p}-m_{\Phi_0})\log R}\longrightarrow\infty.
$$
也可改取 $t\downarrow0$，使 $\alpha\le R^{-10}$。确实，由[只调子层的下方估计](../solid/onset.md#只调一个较小的子层)，把该子层强度降至任意固定的 $\sigma$ 左邻值后，点积比原图小于任意预定负幂，作足够慢的对角选择即可。由[单边重数矩](euler.md#有界源下的稀疏行)，$H_p^-\le C|D|$。因此沿此列 (3) 给出
$$
                     0\le m_{\Psi_{\rm o}}-m_{\Phi_0}=o(t).
$$
只看奇向量自身有 $m_{\Psi_{\rm o}}\ge1$，这里真空均值可能随体积增大。尚未得到扣去真空后的正次数间隔。
