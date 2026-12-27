# 只在占薄层一小部分的点集上发生的大涨落

**研究推导，待复核。** 采用[全部未来点的逐列实验](stripprice.md)在三维 $N=3,4$、偶周期磁化率端点的假设。固定
$$
       0<\eta\le1/100,\qquad
       \rho=1+\eta,\quad\beta=1-2\eta,\quad
                         \gamma=1-3\eta,\quad\delta=\eta .
$$
沿 $D/\tau\to0,\ \tau\to0$ 取该页 (5) 的档 $t=l/R$。以下结论给一份后验选点的必要条件，选法只用振幅报告，在选完后才检验真实振幅。$n=R^3,\ n_t=nt,\ b=b_R,\ Y=n b^2$。

## 同一档的稀疏实权

给每份 $B,P,i$ 使用该页的 $v_{P i,j}(s)$ 及 $z=Z_i^P/b$，$\mathcal E_t$ 同时对块标号、行、后验历史及两份段末副本取均值，归一因子为 $1/n$。设
$$
       a_{P i,j}=\int_B v_{P i,j}(s)\mathbf1_{j\in J_s}\,ds .
$$
于是 $\sum_{P,i} a_{P i,j}^2\le1$，每块只对本块位置计。以下省略行标号。取
$$
   E=\sum_j a_j^2,\qquad
   \mathcal S=\{j:|a_j|>n_t^{-1/2}t^{-1/2+3\eta}\}.
$$
在 $E\le t^{-20\eta}$ 时令 $x_j=a_j\mathbf1_{\mathcal S}(j)$，否则整行置零。则列平方和仍至多一，且每一行都满足
$$
       \boxed{\qquad \sum_j x_j^2\le t^{-20\eta},\qquad
                 |\operatorname{supp}x|\le n_t t^{1-26\eta} .\qquad} \tag{1}
$$
记
$$
       w_*=\frac1{\sqrt{Y t^\beta}}\sum_{j}x_j(q_j-\widehat q_j),
$$
中心化在该块终点。则 $t\lesssim_\eta\tau^{1/(12\eta)}$。置
$$
    \Omega=\left\{ t^{-1+6\eta}\le z\le t^{-1-2\eta},\quad
                t^{-1/2+3\eta}\le w_*\le t^{-1/2-5\eta}\right\}.
$$
有
$$
   \boxed{\begin{aligned}
        \mathcal E_t (z w_* \mathbf1_\Omega)
                            &\gtrsim_\eta \tau^{-1/4} t^{-1/2+2\eta},\\
        c_\eta\tau^{-1/4}t^{1+9\eta}
            \le\mathcal E_t\mathbf1_\Omega
                            &\le C_\eta t^{1-6\eta},\\
        \mathcal E_t w_*^2 &\le C .
   \end{aligned}}                                                   \tag{2}
$$
$\mathcal S$ 的判别是在本段全部时刻的系数积分以后作的，所以 (1) 限制实际空间位置数。它不要求这些位置组成一座小盒或落在未来目标附近。

## 截掉小系数和大行

用 $w$ 表未删减的段末读数。由[终点矩 (5)–(6)](stripprice.md#终点矩)，
$$
          \mathcal E_t z w\gtrsim \tau^{-1/4}t^{-1/2+2\eta}.
                                                                    \tag{3}
$$
有 $\mathcal E_t z\lesssim1$，并由任意高的固定阶矩得
$$
        \left(\mathcal E_t[z^2\mathbf1_{\{z>t^{-1-2\eta}\}}]\right)^{1/2}
                                                 \lesssim_\eta t^2 .
$$
因此 $\|z\|_{2,\mathcal E_t}\lesssim_\eta t^{-1/2-\eta}$。合用 $\|w\|_2\lesssim1$ 及 (3) 即有 $\tau^{-1/4}\lesssim t^{-3\eta}$。

对任何段末历史可测的删减，只要各列的平方和仍至多一，删后读数的 $\mathcal E_t$ 二阶矩至多常数。这用[向量值凸比较 (1)](stripvector.md#一份向量值的凸比较)后再按原图薄层和计算。故上一步的 $z$ 大值都可略去。用 (1) 的门槛删掉的小系数部分，每一行读数的固定 $p$ 阶范数至多 $C_p t^{-1/2+3\eta}$，只需用标量凸比较、整层矩和条件 Jensen。取 $p$ 充分大，$z$ 的 $p/(p-1)$ 阶范数至多 $C_\eta t^{-\eta/2}$。故这一项在 (3) 中代价至多 $C_\eta t^{-1/2+5\eta/2}$。

再删去 $E>t^{-20\eta}$ 的大行。列平方和界给 $\mathcal E_t E\le C$。更重要的是
$$
        \mathcal E_t|\mathbb E_{\rm 末} z|^2\le C .
$$
确实条件均值是 $c_i^P/b$。用[各点截止前 (3)](stripprice.md#在读到自己以前保住响应)，每一未来点只列在该档的有界多块中。于是 $\mathcal E_t[z\mathbf1_{\{E>t^{-20\eta}\}}]\lesssim t^{10\eta}$。在 $z\le t^{-1-2\eta}$ 上，其二阶范数至多 $C t^{-1/2+4\eta}$，故大行也可略去。支撑数界由小系数门槛及保留行的能量上界直接给出。

## 保留的事件

将 $z$ 小于 $t^{-1+6\eta}$ 的部分与 $w_*$ 作二阶 Cauchy，代价至多 $C t^{-1/2+3\eta}$。$w_*$ 小于 $t^{-1/2+3\eta}$ 的正贡献用 $\mathcal E_t z\lesssim1$ 即可。在 $z\le t^{-1-2\eta}$ 上，$w_*>t^{-1/2-5\eta}$ 的代价至多 $C t^{-1-2\eta} t^{1/2+5\eta}$。全部小于 (3) 的所需尺度，得到 (2) 首行。再用 $\Omega$ 内乘积上界及 $z$ 的一次矩即得概率区间。

换言之，若对以上可测的稀疏系数能以
$\mathcal E_t[w_*^2\mathbf1_{\{w_*\ge t^{-1/2+3\eta}\}}]=O(t^{6\eta})$
控制尾，则用 $\|z\|_2\lesssim_\eta t^{-1/2-\eta}$ 与 (2) 作 Cauchy 已足够排除反设。此处仍缺这份尾界。
