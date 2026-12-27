# 用一枚实参数校准同胞的两根腿

**研究推导，待复核。** 与[实根的二次上界](random.md#对数上界)相接。这里允许新腿没有预设正负号。每个胞的两根新腿在真空中应有正确的配对价格。若放入所有异胞后，一对的价格和异胞行和仍有控制，则不必另估最高次系数。

## 只有两根指定腿

令 $P$ 为多仿射偶多项式，系数非负，常数项一，$P(-\mathrm i\,\mathbf z)$ 实稳定。置 $a_{ij}=[x_i x_j]P$。指定第 $1,2$ 根腿，写 $a=a_{12}$、$r_i=\sum_{j>2}a_{ij}$。将其余变量都设为一，记
$$
       P(x,y,\mathbf1)=D(1+u x+v y+kxy),\qquad D\ge1 .
$$
则
$$
      \boxed{\qquad
            u\le r_1,\quad v\le r_2,\quad
            |k-a|\le(1+r_2)(r_1+a r_2).
             \qquad}                                                \tag{1}
$$

为证，置 $p(\mathbf z)=P(-\mathrm i\,\mathbf z)$，固定 $b\in\mathbb R$，作
$$
       f(z)=\frac{\partial_1 p(0,b,z,\ldots,z)}
                          {p(0,b,z,\ldots,z)} .
$$
分母在零等于一。实稳定性和实特化给出 $f$ 在上半平面解析，虚部非正。事实上，将第一变量留在上半平面时对数导数的虚部非正，再让该变量趋零即可。直接读出
$$
            f(0)=-ba,\qquad -f'(0)=r_1+b^2 a r_2 .
$$
这里用到了在 $z=0$ 时分母的导数为 $-b r_2$，分子的导数为 $-r_1$。实系数有理函数 $f$ 只有简单实极点，留数非负，去极点后的多项式部分至多一次且斜率非正。各项由上半平面符号分别在极点和无穷远处可见。因此
$$
                         |f(\mathrm i)-f(0)|\le -f'(0),
$$
每个极点 $\xi\ne0$ 只用 $|\mathrm i-\xi|\ge|\xi|$。取 $b=0$ 给 $u\le r_1$，交换两腿给 $v\le r_2$。然后取 $b=1$，有
$$
                f(\mathrm i)-f(0)=
                    \frac{a-k-\mathrm i(u+a v)}{1-\mathrm i v}.
$$
取分子的实部得 (1)。由非负系数，$D$ 和各读数均为正或零，不需限定 $r_i$ 小才有 (1)。

## 乘积的中心项

设一共有 $n=k+l$ 对标签，其中 $k$ 对分成 $k$ 个胞，各胞一对，写作 $i,i'$。其余 $2l$ 条为端点标签。写
$$
       E=l+\sum_{i=1}^k |a_{ii'}-1|
                   +\sum_{\{\beta,\gamma\}\ {\rm 非同胞}}a_{\beta\gamma}.
$$
末和包括任一端点标签所参加的所有二元项。要抽出的数是
$$
  T=\sum_{I\subseteq\{1,\ldots,k\}}(-1)^{|I|}
      \left[\prod_{i\in I}x_i x_{i'}\,
                         \prod_{\beta\ {\rm 端点}} x_\beta\right]P .
$$
在 $n\ge1$ 时有绝对常数 $C$ 使
$$
                 \boxed{\qquad
                 |T|\le C^n\left[
                  \frac E n\left(1+\frac E n\right)\right]^{n/2}.
                       \qquad}                                     \tag{2}
$$

先把每胞的两变量乘 $q_i,1/q_i$，各端点变量乘 $p_\beta$，其中参数在 $[1,2]$，记改后的多项式为 $P_*$。同胞价格不变，非同胞价格至多乘四。于是将所有变量设为 $t$ 时，
$$
       P_*(t\mathbf1)=\prod_{j=1}^n(1+\lambda_j t^2),
                            \qquad\lambda_j\ge0,\qquad
       \left|\sum_j\lambda_j-n\right|\le4 E .
$$
这里用同一实稳定性，次数不足添零。在 $t=1$ 取对数导数，得到
$$
             \sum_j\frac{2\lambda_j}{1+\lambda_j}=k+O(E).
$$
确实每胞两标签对左边的合计为 $(u+v+2k_0)/(1+u+v+k_0)$，其中 $k_0$ 表 (1) 的 $k$。若 $a\le2$ 且 $r_1+r_2\le1$，(1) 给出与一的差为 $O(|a-1|+r_1+r_2)$，否则用这份贡献介于零与二之间即可。端点每枚贡献至多一。故
$$
           \sum_j\frac{(1-\lambda_j)^2}{1+\lambda_j}
                 =\sum_j(1+\lambda_j)
                          -4\sum_j\frac{\lambda_j}{1+\lambda_j}
                 \le C E .
$$
分别对上面的商和 $1+\lambda_j$ 用几何平均不超过算术平均，得 $|P_*(\mathrm i\mathbf1)|$ 满足 (2) 的上界。

最后在 $P_*(\mathrm i\mathbf1)$ 中对每个 $q_i$ 取常数项，对端点变量取全乘积的系数，所得为 $(-1)^l T$。前者的三种可能次数是 $-1,0,1$，用 $1,3/2,2$ 三点插值即可，后者用两点。总费用至多 $C^n$。同一估计的对数可以按任意概率取平均，右侧只须把 $E$ 改成均值，由对数凹性即得。
