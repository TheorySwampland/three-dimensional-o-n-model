# 小比例分块确定全部颜色的每一阶

**研究推导，待复核。** 三维最近邻零场单位球面，在偶周期磁化率端点先取周期热力学极限。假设 W、可积二荷纪录及[分组整数极限](blockcount.md)所用的共同磁谱和磁根子列。这里允许把全部颜色都分到指定块内，不留额外轴。关键是先固定一个很小的正分块比例，求出对全部比例共同的归一常数。下面对 $N=3,4$ 得到结论，分块之间的转移对任意固定有限 $N\ge3$ 成立。

## 系数与表

在原图取两个独立副本。将前 $1\le k\le N$ 根实轴分成 $b$ 组，$A_i$ 的维数为 $k_i\ge1$。记
$$
       H_i=\langle Y^{A_i},(Y')^{A_i}\rangle,\qquad
       W_k=\sum_i H_i,\qquad Z_k=\mathbb E e^{W_k},\qquad
       B_j(h)=\frac{\Gamma(h+j/2)}{\Gamma(j/2)\,h!}.
$$
取 $2\tau m_i\to s_i>0$，$m=\sum_i m_i,\ s=\sum_i s_i$。置
$$
   C_{\mathbf m}=
       \frac{\mathbb E\prod_i\big[H_i^{2m_i}/(2m_i)!\big]}
                                  {\prod_i B_{k_i}(m_i)},\qquad
   C_{k,m}=\frac{\mathbb E W_k^{2m}}{(2m)!\,B_k(m)} .
$$
均依赖格距。写 $D_*=\prod_{j\ge2}(1-\ell_j^2)^{-1/2}$，$\mathcal L$ 为[单层磁根剖面](../largefield/pressure.md#记号和结论)。当 $N=3,4$ 时，
$$
      \boxed{\quad
          C_{\mathbf m},\,C_{k,m}\ \longrightarrow\
                               D_*^k\,\mathcal L(\sqrt s)^2 .
            \quad}                                                 \tag{1}
$$

若每块 $k_i$ 为一或二，按[多块读法](multi.md)在 $\mathcal P_m$ 下记录各块所有实际位置，不保留伙伴，密度相对 $\sigma$ 写作 $L_{\mathbf m}$。与[同样打乱的独立普通桥](independent.md)的密度 $G_{\mathbf m}=\prod_i G_{m_i}$ 有
$$
       \boxed{\quad
        \mathbb E_\sigma |L_{\mathbf m}-G_{\mathbf m}|^2
                                     \longrightarrow0 .
            \quad}                                                 \tag{2}
$$
这包括三分量一张平面表和一张实表，四分量两张平面表，以及每根实轴都分别给一张表的情形。所有极限在各 $\tau m_i$ 的任意固定正紧区间上一致，极限值中的 $s$ 此时用 $2\tau m$。

## 固定总次数后转移

以下暂不限制 $N$ 为三、四。证明
$$
                  C_{\mathbf m}=C_{k,m}+o(1)(1+C_{k,m}).
                                                                    \tag{3}
$$
$b=1$ 时无事可做。用 $d\mathbb Q_k=e^{W_k}d\mathbb P^{\otimes2}/Z_k$。设 $T_k,x_k$ 是[全维矩阵与向量](integer.md#二次型的一根大特征值)向前 $k$ 轴的压缩。存在 $c>0$，使
$$
            \mathbb Q_k\{\|T_k-x_k x_k^{\mathsf T}\|>\tau^c\}
                     \le C_p\tau^p\qquad(p<\infty).
$$
对 $k=N$ 用该文 (2) 的任意高阶矩，$c$ 取比其幂次小。对 $k<N$ 将第二层其余轴一起反号，在事件的 $\mathbb Q_N$ 积分中取 $\cosh(W_N-W_k)\ge1$，故同一概率只须再乘 $Z_N/Z_k=O(\eta^{k-N})$，用[部分轴的压强](catalog.md#归一常数与平方)。幂次仍可任取。

令 $\rho_h(t)=\tau^{-1}\mathbf1_{t>0}e^{-t/\tau}(t/\tau)^{2h}/(2h)!$。对第二层逐块反号，有
$$
    \frac{\mathbb E\prod_i\big[H_i^{2m_i}/(2m_i)!\big]}
                           {(2\tau)^b Z_k}
            =\mathbb E_{\mathbb Q_k}\prod_i\rho_{m_i}(\tau H_i).
                                                                    \tag{4}
$$
右侧只须保留上述好集及每个 $\tau H_i$ 落在 $s_i$ 的小邻域，误差 $o(1)$。密度上界 $O(\tau^{-1/2})$，离开任一固定小邻域就指数小，故亦可取充分慢缩到零的邻域。

给定好矩阵，在这 $k$ 维中作均匀共同旋转。$t=\operatorname{tr} T_k=\tau W_k$ 不变。在所取区间内，[块内换元 (2)](blockcount.md#在已读子空间再旋转)给前 $b-1$ 个块迹的条件密度一致为
$$
       f_s+o(1),\qquad
       f_s=s^{1-b}\frac{\Gamma(k/2)}{\prod_i\Gamma(k_i/2)}
                             \prod_i(s_i/s)^{k_i/2-1}.
$$
这里 $t$ 也在 $s$ 的小邻域内。故旋转后 (4) 右侧为
$$
     (f_s+o(1))\,\mathbb E_{\mathbb Q_k}
             (\rho_{m_1}*\cdots *\rho_{m_b})(\tau W_k)+o(1).
$$
去掉卷积中的邻域限制时，每次可用被去掉的那份密度在外面的上确界乘其余密度的一次积分。好集限制也可去掉，因为卷积仍有 $O(\tau^{-1/2})$ 的上界。

这一卷积是形状 $2m+b$ 的 Gamma 密度，在 $t>0$ 处等于
$$
       \rho_m(t)\,(t/\tau)^{b-1}\frac{(2m)!}{(2m+b-1)!}.
$$
额外因子在 $s$ 的慢缩邻域内一致趋一，邻域外两份密度上确界均可取为 $o(1)$。因此 (4) 的右边是
$$
           (f_s+o(1))\,\frac{\mathbb E W_k^{2m}}
                                     {2\tau Z_k(2m)!}+o(1).
$$
按 Gamma 比的渐近式，
$$
          \frac{\prod_i B_{k_i}(m_i)}
               {(2\tau)^{b-1}B_k(m)}\longrightarrow f_s,\qquad
          \frac{B_k(m)}{2\tau Z_k}\asymp1 .
$$
由此得到 (3)。特别是没有假设未知的径向系数已有局部极限。

## 两种颜色块中的小块

现在 $N=3,4$。当每个 $k_i\in\{1,2\}$ 时有精确等式
$$
                     C_{\mathbf m}=p_m^2\mathbb E_\sigma L_{\mathbf m}^2 .
                                                                    \tag{5}
$$
对每块在竖边位置处展开，平方消去该表参考位置权。实轴的系数为 $((2m_i-1)!!)^2/(2m_i)!=B_1(m_i)$，平面用两种相反荷各 $m_i$ 枚，系数为 $1=B_2(m_i)$，详见[固定幂的平方积分 (2)](saddle.md#平方积分)。此恒等式允许无剩余轴。

若 $k\le2$，取单块，用[平方密度 (5)](independent.md#三四分量的平方密度)及[不重号近似 (7)](../largefield/remainder.md#停在第-m-条桥)即得 $C_{k,m}\to D_*^k\mathcal L(\sqrt s)^2$。对 $k=3,4$，取两块，首块维数二，第二块维数 $k-2$。这两块可以放入两个至多二维的正交互补空间。指定条数 $a+h=m$，$h/m\to\epsilon\in(0,1)$。用两块反序得
$$
     p_m L_{(a,h)}
         \le p_a p_h L^{(1)}_{a;0}L^{(2)}_{h;0}.
$$
这里右边是各自只在一块读表的密度与质量乘积，另一个块不含任何标记。由 (5) 及两个单块的结论，
$$
     \limsup_R C_{(a,h)}
        \le D_*^k\,\mathcal L(\sqrt{(1-\epsilon)s})^2
                              \mathcal L(\sqrt{\epsilon s})^2 .       \tag{6}
$$
(3) 说明 $C_{k,m}$ 有界且有同一上界。先按上述固定 $\epsilon$ 取格距极限，再令 $\epsilon\downarrow0$，$\mathcal L(0)=1$，故右边化为 (1) 中的值。

为得匹配下界，只需单层弱极限。对任何一、二维分块，在 $L_{\mathbf m}d\sigma$ 下，计数和净流的固定经验前缀趋于[共同移动磁窗](multi.md#同时移动多根磁窗)所得的独立高斯前缀。该证明中删去报告测试和未读轴后不变，所有块的实场仍只用一根合场。相对 $\sigma$ 下的极限标准高斯，其前缀密度为[逐块乘积](multi.md#结论) $\Psi_J$。

以 $\Psi_J\wedge L$ 作有界测试，用 Cauchy，先取格距极限再开截断、增大前缀，得到
$$
          \liminf_R \mathbb E_\sigma L_{\mathbf m}^2\ge D_*^k .
$$
结合 (5)、$p_m\to\mathcal L(\sqrt s)$，即得两块的下界。由 (3) 这也给 $C_{k,m}$ 的下界，从而证明 (1)，包括含大于二维块的任意再分组。

最后用 (1)、(5) 给出的平方范数极限及同样的前缀内积，得
$$
       \lim_{J\to\infty}\lim_{L\to\infty}\limsup_R
          \mathbb E_\sigma |L_{\mathbf m}-\Psi_J\wedge L|^2=0 .
$$
独立普通桥也有同一逼近，由[独立桥的平方范数与前缀 (2)–(4)](independent.md#打乱一份独立平面表)逐块使用，得到 (2)。此处每块只指定方向与位置，没有读出实际伙伴。

若 $k<N$，还可把 $j$ 条追加桥作为一张新的实轴表，再将这张表的位置全部积去。由条件 Jensen，(2) 对旧表密度 $d\Lambda_{\mathbf m;j}/d\sigma$ 仍成立，前提是 $\tau j$ 也留在固定正紧区间。这一步不涉及已用完全部颜色后再追加桥。
