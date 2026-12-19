# 自由柱的边际电荷能隙与刚度衰减

本稿证明一个对任意柱长成立的谱估计。它把短柱刚度与长柱刚度之比造成的损失降到对数，并给出跨尺度的压强上下界。尚未证明三维临界刚度一致有界。

## 结论

取零场最近邻 XY，单边权为 $\exp(\beta\cos(\theta_x-\theta_y))$，$0<\beta<\infty$，单点参考测度为圆周 Haar 概率。固定有限连通自由截面 $B\subset\mathbb Z^2$，记 $M=|B|$。令

$$
 U(\omega)=\beta\sum_{x\sim y\text{ in } B}\cos(\omega_x-\omega_y),\qquad
 K(\omega,\omega')=
 \exp\left(\frac{U(\omega)+U(\omega')}2+
      \beta\sum_{x\in B}\cos(\omega_x-\omega'_x)\right)
$$

（横向每边一次）。在 $f(\omega+\alpha)=e^{iq\alpha} f(\omega)$ 的扇区取范数 $\lambda_q$，置

$$
 E_q=\log(\lambda_0/\lambda_q),\qquad
 d_q=E_q-E_{q-1}\quad(q\ge1).
$$

两端各层全固定，$Z_n(\varphi)=K^n(\mathbf0,\boldsymbol\varphi)$，$t_n=-(\log Z_n)''(0)$。端层计半权只差与角无关的常数。存在绝对常数 $c_0,C_0>0$ 和只依赖 $\beta$ 的 $c_\beta>0$，对所有 $n>k\ge2$、整数 $q\ge1$ 有

$$
 \boxed{t_n\le C_0(q-1)+C_0 e^{-c_\beta(n-k)d_q}t_k.} \tag{1}
$$

特别地，当 $q=1$ 或 $q-1\le c_0 t_n$ 时，

$$
 \boxed{\frac{E_q}{q}\le d_q\le
 \frac{C_\beta}{n-k}\left(1+\log\frac{t_k}{t_n}\right).} \tag{2}
$$

这一估计还有一项加强。记 $H_B(s)=\sup_{m\in\mathbb Z}(sm-E_m)$。对任意 $A>0$ 及上述 $n,k$，

$$
 b(A)t_n\le (n-k)H_B\!\left(\frac A{n-k}\right)+2\log(2)t_k,\qquad
 b(A)=4\log\cosh(A/2). \tag{3}
$$

对比[原谱估计 (5)–(6)](../lee/spectrum.md)，(2) 在所有半径直接控制边际能隙，尤其允许前一尺度的刚度远大于当前刚度。(3) 则不必先选出一个荷。

## 谱与相对角的输入

引用以下研究稿在 [ba72157 的版本](https://github.com/TheorySwampland/three-dimensional-o-n-model/tree/ba72157b49a02edb5ee75df99ff90eace83f0373/research/ising-to-o-n/work)。所需事实及其适用理由如下。

* [相对角分解](../lee/phase/angle.md)给 $Z_n(\varphi)/Z_n(0)$ 为 $\prod_i(1-p_i+p_i\cos\varphi)$ 的复紧集一致极限，$0\le p_i\le1/2$，$\sum_i p_i\to t_n$。删去端层后只是内部第一、末层上的两组强度 $\beta$ 的非负场，$n=2$ 时允许重合。
* [传递谱 (3)–(4)](../lee/spectrum.md)给 Fourier 系数 $b_m(n)\ge0$、$b_m(n)\le\lambda_m^{n-k}b_m(k)$，以及
  $$
   0\le D_n:=\log\frac{Z_n(0)}{\lambda_0^n\psi_0(\mathbf0)^2}
          \le 2\log(2)t_n ,
  $$
  其中 $\psi_0$ 为正单位基态。该论证只用截面有限连通。具体地，卷积的 Bessel 系数严格正，层内半权有非负 Fourier 系数，故每个扇区最大特征向量可取 Fourier 系数非负，在全零层取正值。谱矩给出 $b_m(n)^{1/n}\to\lambda_m$，且 $D_n\ge0$。在无限自由柱中对两层作正交钉扎得到 $Z_n(\pi/2)\le\lambda_0^n\psi_0(\mathbf0)^2$，用角分解即得上界。各三点质量 $(p_i/2,1-p_i,p_i/2)$ 对数凹，卷积及逐点极限保留对数凹，取 $n$ 次根给出 $E_m$ 偶且整数凸。正核最大本征值单重，故 $d_q\ge d_1>0$。
* [相位 Rayleigh 单调性](../lee/phase/rayleigh.md)给 $t_n\le t_k$。在长柱中把第 $k$ 层也锁到右端，右半段即贡献与角无关的因子。该操作可先加到右标签的有限铁磁边再送至无穷。沿时间均分角差并丢弃得分的方差还给 $t_k\le\beta M/k$。有限正耦合有 $t_n>0$，例如保留一条纵链即可。

## 在虚角上同时使用上下界

记 $\Delta=n-k$。对 $0\le p\le1/2$，凹函数 $\log(1+p(\cosh A-1))$ 不小于连接区间端点的弦。因此

$$
 \log\frac{Z_n(-iA)}{Z_n(0)}
 \ge 2t_n\log\frac{1+\cosh A}{2}=b(A)t_n .
$$

另一方面按荷求和，

$$
 \frac{Z_n(-iA)}{Z_n(0)}
 \le e^{D_k-D_n}\sum_m
       \frac{b_m(k)}{Z_k(0)} e^{A m-\Delta E_m}
 \le \exp\{D_k-D_n+\Delta H_B(A/\Delta)\}.
$$

有限柱的角配分在每个有界复带上有界，故上述 Fourier 求和绝对收敛。代入 $D$ 的界得到 (3)。由整数凸性，若 $\Delta d_q\ge A$，则 $m\ge q$ 时 $E_m\ge (m-q+1)d_q$，$m<q$ 时用 $E_m\ge0$ 即可，因而

$$
 t_n\le \frac{A}{b(A)}(q-1)+\frac{2\log2}{b(A)}t_k. \tag{4}
$$

固定 $A=4$，写 $\rho=2\log(2)/b(4)<1$。以步长 $\ell=\lceil4/d_q\rceil$ 连用 (4) 共 $j=\lfloor\Delta/\ell\rfloor$ 次，余长用单调性。得

$$
 t_n\le \frac4{b(4)(1-\rho)}(q-1)+\rho^j t_k . \tag{5}
$$

若 $q-1\ge t_n/2$，(1) 已成立。其余情形 $q\le1+\beta M/2$。在独立的 $M$ 条时间链上分配 $2q$ 个单位荷，各链荷 $m_x\le\lceil2+\beta\rceil$。在两端分别接线成两个自由角的有限柱中，第 $2q$ 个余弦矩为 $b_{2q}(n)/b_0(n)$，由 Ginibre 不等式随横向增边不减。独立链的分子至少包含所选分配的乘积，分母在取 $n$ 次根后趋于 $I_0(\beta)^M$。因此

$$
 (q+1)d_q\le E_{2q}
 \le\sum_x\log\frac{I_0(\beta)}{I_{m_x}(\beta)}
 \le 2q\max_{1\le m\le\lceil2+\beta\rceil}
                 \log\frac{I_0(\beta)}{I_m(\beta)}.
$$

这里 $I_m$ 为修正 Bessel 函数。于是 $\ell\le (4+C_\beta)/d_q$，(5) 给 (1)。取 $c_0\le1/(2C_0)$，把第一项移至左边即得 (2)。

## 临界尺度与压强

现在 $B=B_R=[-4R,4R]^2\cap\mathbb Z^2$，$L=2R+2$，$\mathcal T_R=t_L$。按[短柱分片](../lee/spectrum.md)，$R\ge16$ 时 $t_{L/2}\le C\mathcal T_{\lfloor R/8\rfloor}$。由 (2) 得

$$
 R d_q(R)\le C_\beta\left(1+
     \log_+\frac{\mathcal T_{\lfloor R/8\rfloor}}{\mathcal T_R}\right)
 \quad(q-1\le c_0\mathcal T_R). \tag{6}
$$

记 $g_\beta(s)=\sup_R H_{B_R}(s)/|B_R|$。有跨尺度估计，对 $R\ge16$ 成立

$$
 c R^3 g_\beta(1/R)\le \mathcal T_R
 \le C R^3\sum_{j=0}^{J-1}
 \frac{\rho^j}{(j+1)^2}
 g_\beta\!\left(\frac{32(j+1)^2}{R}\right)
     + C\beta R \rho^J,\qquad J=\lfloor\sqrt{R/4}\rfloor. \tag{7}
$$

左边用[化学势压强 (5)](../lee/potential.md)取柱长 $8R$。右边从 $n_0=L$ 向前递推 $n_{j+1}=n_j-\Delta_j$，其中 $\Delta_j=\lfloor R/(4(j+1)^2)\rfloor$。在 $j<J$ 有 $R/(8(j+1)^2)\le\Delta_j\le R/(4(j+1)^2)$，且 $\sum_j\Delta_j\le\pi^2 R/24<R$。逐步用 (3) 取 $A=4$，用 $H_B\le M g_\beta$ 与 $g_\beta$ 在非负轴不减，末段用 $t_{n_J}\le\beta M/R$。这就给出 (7)。

因此对任意固定 $\alpha\ge0$，零附近 $g_\beta(s)=O(|s|^3(1+\log(1/|s|))^\alpha)$ 与 $\mathcal T_R=O((1+\log R)^\alpha)$ 等价。右推左用 (7) 左边及单调性，左推右在和中用 $\sum_j\rho^j(j+1)^4<\infty$，自变量超过小常数的部分由 $g_\beta(s)\le\beta(\cosh s-1)$ 在 $[0,8]$ 有界及指数尾处理。对任意 $2\le a\le3$，同理 $g_\beta(s)=o(|s|^a)$ 等价于 $\mathcal T_R=o(R^{3-a})$，将小参数部分除以 $R^{3-a}$ 后用可和支配即可。

最后固定 $\beta=\beta_\chi$，即全格自由态点积磁化率首次发散的逆温度。此处用[接线串联 (4)](../lee/series.md)的临界输入 $\mathcal T_R\ge c_*>0$。取 $q=1$ 对 (6) 的原始对数形式沿 $R_i=8^i$ 求和。由于 $t_{L/2}\le C\mathcal T_{R_{i-1}}$，对任意 $b\ge a\ge2$ 有

$$
 \sum_{i=a}^b R_i E_1(R_i)
 \le C_\beta\left(b-a+1+\log\frac{\mathcal T_{R_{a-1}}}{c_*}\right). \tag{8}
$$

特别地从 $a=2$ 开始，$R_i E_1(R_i)$ 的算术平均一致有界。在至少一半的这些尺度上 $R_i E_1(R_i)\le C'_\beta$，因而取 $s_i=(C'_\beta+1)/R_i$ 得 $g_\beta(s_i)\ge c_\beta s_i^3$。这把已有的无界子列下界加强为几何尺度中的正下密度下界。

还可直接控制小压强的对数测度。令 $m_R=E_1(R)$，由一荷两端接线矩随横截面扩大而上升，取长柱极限知 $m_R$ 不增。按八进区间分组，(8) 给 $\sum_{R\le N}m_R\le C_\beta\log(2N)$。写 $r(s)=\min\{R:m_R\le s/2\}$。上式与单调性给 $m_R\le C_\beta\log(2R)/R$，故 $r(s)\le C_\beta s^{-2}$（$0<s\le1$）。用 $g_\beta(s)\ge s/(2|B_{r(s)}|)$ 以及 $r(s)=1+\sum_{R\ge1}\mathbf1_{\{s<2m_R\}}$，有

$
 \int_\epsilon^1\sqrt{\frac{s^3}{g_\beta(s)}}\,\frac{ds}{s}
 \le C\int_\epsilon^1r(s)\,ds
 \le C\left(1+2\sum_{R\le r(\epsilon)}m_R\right)
 \le C_\beta\log(2/\epsilon). \tag{9}
$

从而 $g_\beta(s)<\delta s^3$ 的上对数密度至多 $C_\beta\sqrt\delta$，这里的密度将 $(\epsilon,1)$ 中的 $ds/s$ 测度除以 $\log(1/\epsilon)$ 再取上极限。

(1)–(7) 在有序相也适用。它们控制给定刚度时的谱与压强，(8) 控制一荷能隙偏大的频率。尚缺对固定大荷的反向估计，尤其在 $\mathcal T_R$ 大而与较短尺度同阶时，(6) 仍允许线性谱。不能据此推出非高斯性。
