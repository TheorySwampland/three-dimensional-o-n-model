# 稀疏地给出一根横轴的带噪真值即可预测整盒纵磁涨落

**研究推导，待复核。** 用[逐点换势的中等偏差](spatial.md)消去一份条件配分的线性项。可以只在很少的位置观察一根横轴，每处有独立的固定高斯噪声。主磁场强度没有四阶亏损的第四根尺度限制，分量数也没有上限。不需要 $b_R/g_R$ 的正下界。

## 报告与结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。假设 W，沿[逐点换势](spatial.md#设定)的可积二荷纪录和共同子列。用该页的方差一主磁窗 $M=\sqrt2\sum_i f_i s_i$，$f_i\asymp 1/(R^3\sqrt{g_R})$ 在整盒成立。固定正交实单位向量 $n,j$，写
$$
     X(g)=\sqrt2\sum_i g_i (s_i\cdot n),\qquad
      \epsilon=1-\frac2{h^2}\log\langle e^{h X(f)}\rangle_0 .
$$
取 $h\to\infty$ 且 $\epsilon\to0$，例如 $h=o(d^{-1/2})$，其中 $d=1-\langle X(f)^4\rangle_0/3$。用 $\pi_h$ 表按 $e^{h X(f)}$ 倾斜的真实律，并在需要时一并抽取下述报告。对盒内每点独立以概率 $p$ 选取，给出所选位置和每处的一份实报告
$$
              O_i=\sqrt{\lambda}\,s_i\cdot j+\xi_i,\qquad
     0<\lambda\le1,\qquad \xi_i\ \text{独立标准高斯}.
$$
选点、噪声都独立于自旋。允许 $p,\lambda$ 随格距改变，报告资料记为 $\mathcal O$。则每个固定 $C$ 有
$$
 \boxed{\qquad
      p\lambda^2 h^2 R^3 b_R^2\longrightarrow\infty
        \quad\Longrightarrow\quad
        \sup_{|g_i|\le C f_i}
                 \mathbb E_h\operatorname{Var}_h(X(g)\mid\mathcal O)
                            \longrightarrow0 .
       \qquad}                                                       \tag{1}
$$
窗在看报告以前选定，允许带号和逐格振荡。$h^2b_R=O(1)$，见下文。可取 $\lambda=1$，平均读数略大于 $1/(h^2 b_R^2)$，且为 $o(b_R^{-2})$。也可取 $p=1$，让 $\lambda$ 略大于 $1/(h R^{3/2} b_R)$。总信息不足时没有作反向推断。

### 给定报告之后的零场谱

令 $\pi^O_0$ 表**零场**先验接到这份报告后的条件律，$Z_O(w)=\pi^O_0 e^{w X(f)}$。仍按 $\pi_h$ 抽报告。任一份报告只在 $j$ 轴加实场和非正二次势，并保留 $n$ 轴翻号。因此有[一轴的实锥](../../continuity/cone-source.md#实铁磁图)及偶 Lee–Yang 乘积。在 (1) 的条件下，
$$
 \boxed{\qquad
       h^{-2}\log Z_O(hz)\longrightarrow z
               \quad(\Re z>0),\qquad
       \pi^O_0 X(f)^2\longrightarrow\infty
                    \quad\text{均依报告概率}.
       \qquad}                                                       \tag{2}
$$
第一式在紧集上局部一致含固定阶导数，取正实轴上的实对数延拓。相应加权磁根分布趋于[条件谱律 (1)](../continuation/weight/law.md#结论)的反正弦分布。特别在非常稀疏的真实横轴报告下，重新将纵向磁场置零的方差也必须发散。

## 把振幅读数改成噪声的平方

记 $\sigma=\max(1/h,\sqrt\epsilon)$，取
$$
        u_i=\frac{2R^3\sqrt{g_R}\,g_i}{\alpha p_F(i/R)},
        \qquad T=jj^\top-I/N,\qquad
        D=\frac1{R^3 b_R}\sum_i u_i((s_i\cdot j)^2-1/N).
$$
$u_i$ 有共同上界，且[移动磁窗](spatial.md#设定)正好是 $g$，$Tn=-n/N$。由[中等偏差 (5)](spatial.md#小势下同时改变磁窗)，对任一固定正负实常数 $t$，
$$
         \log\mathbb E_h\exp\left\{
           t\sigma\left[D-\mathbb E_hD+
                   \frac{2h}N(X(g)-\mathbb E_h X(g))\right]\right\}
                                  =o(h^2\sigma^2).
                                                                    \tag{3}
$$
给定自旋后用独立选点和报告，定义
$$
            \widehat D=\frac1{pR^3b_R}\sum_{i\ {\rm 入选}}u_i
                                    \left[\frac{O_i^2-1}{\lambda}
                                                   -\frac1N\right].
$$
则条件均值为 $D$，且对每个固定 $t$ 一致有
$$
        \log\mathbb E[e^{t\sigma(\widehat D-D)}\mid s]
                   \le\frac{C_t\sigma^2}{p\lambda^2 R^3 b_R^2}
                    =o(h^2\sigma^2).
$$
确实给定自旋时每处 $\lambda$ 乘方括号有统一的小正绝对值指数矩。乘上选点指示后，指数的二阶 Taylor 余项另乘 $p$。只须 $\sigma/(p\lambda R^3 b_R)\to0$，它由 (1) 和 $h^2 b_R=O(1)$ 得出。后者因为
$\pi_h X(f)/h\ge1-2\epsilon$，而 $X(f)\le C/\sqrt{g_R}$，且 $b_R\lesssim g_R$。因此 (3) 在用 $\widehat D$ 替换 $D$ 时不变。

## 条件配分的两个方向

固定报告值，定义
$$
          P_O(z)=h^{-2}\log\pi_0^O
                        \exp\{h(X(f)+zX(g))\}.
$$
在某个只依赖 $C$ 的圆盘 $|z|\le c$ 内，$P_O$ 解析且
$$
                 \sup_{|z|\le c}|P_O'''(z)|
                   \le C_1\,\pi_h^O X(f)/h ,
                                                                    \tag{4}
$$
其中 $\pi_h^O$ 是加场并收到同一份报告后的律。确实取 $4cC<1$，在 $|z|\le 2c$ 用[实锥](../../continuity/cone-source.md#实铁磁图)对非负纵向实部作开锥逼近，再用正实配分排除恒零。取模后可以把所有纵向源增至 $2h f$，因给定纵轴绝对值和其余真分量后，纵轴符号为铁磁 Ising，非负实场下各点均值非负。故实部至多 $h^{-2}\log Z_O(2h)$。对数配分关于场强平方凹，关于实场强凸，所以
$$
         0\le P_O(0)\le h^{-2}\log Z_O(2h)
                           \le 4h^{-1}\pi_h^O X(f).
$$
由正实部函数的圆盘估计及 Cauchy 即得 (4)。右端按报告平均有界，因为 $\mathbb E_h X(f)\le h$。

记 $\widehat D$ 替换后 (3) 方括号中的量为 $L$。对每个符号先给定报告，由对数凹性
$$
        \mathbb E_h\big[\log\pi_h^O e^{\pm\sigma L}\big]
                                \le\log\mathbb E_h e^{\pm\sigma L}
                                    =o(h^2\sigma^2).
$$
相加以后，所有报告可见项及确定项都相消。所得左边为
$$
    h^2\,\mathbb E_h
            [P_O(2\sigma/N)+P_O(-2\sigma/N)-2P_O(0)] .
$$
用 (4) 展开，除 $h^2\sigma^2$ 后即为
$4\mathbb E_h\operatorname{Var}_h(X(g)\mid\mathcal O)/N^2+O(\sigma)$。
这证明 (1)，并不要求 $h\sigma$ 有界。

对 (2)，所引[解析刚性引理](../continuation/weight/law.md#一个由复源模界得到的刚性引理)只需
$$
                  \pi_h^O X(f)/h\to1,\qquad
                           \operatorname{Var}_{\pi_h^O}X(f)\to0
$$
依概率成立。前者由 $\pi_h X(f)/h\to1$ 和主磁纵向方差至多一，后者由 (1)，故引理适用。即使在热力学极限的表上也可先从充分大周期图传递：固定格距的报告似然对有限坐标连续且严格正，零外场的条件配分在复紧集上一致取限。所有主结论也可在随格距选定的充分大有限周期体积上使用。

## 固定横向真值和多块

以同样选点给出 $s_i\cdot j$ 的真值时，可以模拟上面的 $\lambda=1$ 报告，故 (1) 仍成立。若不抽稀，给一整块的逐点平方振幅，也能从 (3) 直接得到相应的全场预测。具体地，固定一个非平凡正交分块，给定各点各块的平方振幅，$n$ 在第 $b$ 块的投影长度记为 $\rho_b$，非零时单位方向记为 $n_b$。则
$$
        \sum_{b:\rho_b>0}
           \sup_{|g_i|\le C f_i}
              \mathbb E_h\operatorname{Var}_h
                   \left(\sqrt2\sum_i g_i n_b\cdot s_i
                              \,\middle|\,\text{所有块振幅}\right)
                      \longrightarrow0 .
                                                                    \tag{5}
$$
事实上在 (3) 用任一块的正交投影减去其秩的 $1/N$ 倍乘单位阵作 $T$，将 $2X(g)/N$ 换成 $-2\sqrt2\sum_i g_i(Tn)\cdot s_i$。二荷项已知。给定振幅后各角图独立，第 $b$ 块的场强是 $\rho_b h$，非零投影处用 (4) 各自作二阶差分，两个符号相加后方差系数均严格正，因为 $T$ 在每块上的特征值非零。这里分块及 $n$ 固定。于是[多块似然与条件谱](../continuation/weight/joint.md)所需的条件方差成立。分成全部实轴且各场分量非零时，条件 Ising 的正关联还允许将每个上确界移入期望：给定振幅后任意受控实窗的方差至多为 $C^2$ 倍同一轴 $f$ 窗方差。
