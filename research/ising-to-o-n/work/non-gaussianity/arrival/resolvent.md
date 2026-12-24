# 删除一枚电荷后的根分布与两个逆核能量

**研究推导，待复核。** 取[磁端输运的确定极限](transport.md)的假设和记号。把给定电荷表时的齐次实稳定多项式沿任一空间测试取根，删除一枚磁端给出这些根上的一个概率分布。它的二次矩及条件方差在磁端数趋于无穷时各有一份逆磁核能量，两者之和受根的四次矩控制。尚未排除同时满足这些条件的核。

## 结论

在三维最近邻、固定 $N\ge3$、周期磁化率端点、W 和可积二荷纪录上，采用[固定磁端数](coupling.md#固定磁端数的矩)的抽样，取任一固定 $0<\tau<1$。本页用连通图且各边双向正的分配。给定光滑紧支非负磁窗 $f$，$G(f,f)=1$，写
$$
      p=G*f,\qquad d\nu=f p\,dx,\qquad
      P h=\frac{G*(fh)}{p},\qquad
      a_h=\int h\,d\nu,\qquad
      G_{hk}=G(fh,fk)=\int k\,Ph\,d\nu .
$$
只看 $f$ 的支撑，$P$ 是可逆 Markov 算子。下文实测试均光滑。约定
$$
           \|z\|_{P^{-1}}^2=\sup_{k}
                  \left(2\int z k\,d\nu-G_{kk}\right).
$$

先取偶周期热力学及格距极限，随后送磁端数 $m$ 到无穷。下文构造两份由根的矩确定的可测函数 $L_h,M_h$，可取共同子列。二者在 $h$ 上都是二次型。记 $\omega_4(h)$ 为平均四次根矩的极限。则有
$$
 \boxed{\begin{aligned}
        &(Ph)^2\le M_h\le L_h,\qquad
                        \int L_h\,d\nu=G_{hh},\\
        &\|L_h\|_{P^{-1}}^2+\|L_h-M_h\|_{P^{-1}}^2
                  \ \le\ \omega_4(h)
                  \ \le\ \int h^2 L_h\,d\nu .
 \end{aligned}}                                                       \tag{1}
$$
另外 $(k,h,g)\mapsto \int k L(h,g)\,d\nu$ 全对称，$L(h,g)$ 由 $L_h$ 极化而得。$L(h,1)=M(h,1)=Ph$。在 $0\le h\le1$ 时还有 $L_h\le Ph$。

当 $G(x)=1/|x|$ 时，若 $\|z\|_{P^{-1}}$ 有限，则存在全空间的齐次 Sobolev 函数 $Z$，在 $\{f>0\}$ 上等于 $p z$，且
$$
             \frac1{4\pi}\int |\nabla Z|^2=\|z\|_{P^{-1}}^2 .
$$
确实，由 Green 公式，$G_{kk}$ 是 $G*(f k)$ 按左边能量的范数平方。对这些函数的闭线性张成作 Riesz 表示，$Z$ 代表泛函 $G*(f k)\mapsto\int z k\,d\nu$。从而 $\int Z f k=\int z k\,d\nu$，给出所述等式及支撑内限制。

## 在删去的磁端处取根

固定一份电荷表 $n$，$m=\sum n_i\ge1$。本页把 $L=\sum b_i w_i$ 这一线性读数另写成 $\mathcal L$，以和 (1) 区分。取未经 $\sqrt m$ 缩放的实参数 $t$，令
$$
        R_t=\frac{C_n(b+tbh)}{C_n(b)}
                         =\prod_{l=1}^m(1+t\lambda_l),\qquad
        T_j(h)=\frac1m\sum_l\lambda_l^j,\qquad
        \mu_i=\frac{u_i}m.
$$
[实根计算](transport.md#实根和比值)给 $|\lambda_l|\le\|h\|_\infty$，也可直接把 $h$ 平移常数来得到 $\min h\le\lambda_l\le\max h$。$T_j$ 是 $h$ 的 $j$ 次齐次式，由 $\log R_t$ 在零的系数给出。$T_1(h)=U_h/m$，$T_2(h)=D(h,h)$。

对 $b_i>0$，在[实根与比值](transport.md#实根和比值)的部分分式里把分母取成 $C_n$，得支在 $\{\lambda_l\}$ 上的概率 $\pi_i$，满足
$$
     \frac{C_{n-e_i}(b+t b h)}{C_{n-e_i}(b)}\frac1{R_t}
                      =\int\frac{d\pi_i(\lambda)}{1+t\lambda}.
$$
在 $b_i=0$ 处不必指定 $\pi_i$。记 $d_i(h)=\int\lambda\,d\pi_i$，$q_i(h)=\int\lambda^2\,d\pi_i$，分别为一次、二次式。以下 $d_i(h)$ 是删除时的增量，不是[同点概率](fourier.md)。

将 $\log C_n$ 在 $b+t b h$ 处沿 $b k$ 求一次导数，再除以 $m$。上式展开后逐项比较，得
$$
   T_{j+1}(k,h,\ldots,h)
           =\sum_i \mu_i k_i\int\lambda^j\,d\pi_i,\qquad
    d_i(h)=U_h(n)-U_h(n-e_i).                                      \tag{2}
$$
左边用 $T_{j+1}$ 的对称极化。取 $k=1$，由根的平移，左边为 $T_j(h)$，$T_0=1$。因此
$$
       \sum_i\mu_i\pi_i=\frac1m\sum_l\delta_{\lambda_l}.
$$
特别是用 (2) 以及 Cauchy，
$$
   T_4(h)^2=\left(\sum_i\mu_i h_i\int\lambda^3\,d\pi_i\right)^2
             \le \left(\sum_i\mu_i h_i^2 q_i(h)\right)T_4(h).       \tag{3}
$$

## 取限

按 $\mathbb E_{m+1}$ 抽取 $m+1$ 枚的表，在该表内按 $\mu_i$ 选点，把 $i$ 映到 $i/R$。对测试 $k$ 定义
$$
   \int k L_h\,d\nu=\lim\mathbb E_{m+1}\sum_i\mu_i k_i q_i(h),
       \qquad
   \int k M_h\,d\nu=\lim\mathbb E_{m+1}\sum_i\mu_i k_i d_i(h)^2 .
$$
记 $\omega_4(h)=\lim\mathbb E_m T_4(h)$。上述 $m+1$ 枚表里的根、增量、均值及 $\mu_i$ 全按当前的 $m+1$ 计算。

由[两张表的极限 (1)](transport.md#结论)，$\mu$ 按测试收敛于 $\nu$，加一份 $d_i(h)$ 后趋于 $(Ph)\nu$。根和测试都有界，对可数稠密测试集抽取共同子列，再以极化和上界延拓即可定义上述诸量。于是 $L_h\ge M_h\ge(Ph)^2$ 由两次条件 Jensen 得到，后一个不等式也可在 $\sum_i\mu_i k_i(d_i(h)-g_i)^2\ge0$ 中取极限，再对连续 $g$ 逼近 $Ph$。其余第一行及对称性由 (2) 得到。

对 $T_j$ 的均值，固定 $j$ 时在上述极限中可以用 $m$ 替换 $m+1$。确实，按[固定表删除](coupling.md#两种转移)的概率 $\mu_i$ 从 $m+1$ 枚中删一枚，新表相对 $\mathbb P(\cdot\mid m)$ 的密度为 $V_1/\mathbb E_m V_1$。将 $(m+1)!\,C_{n+e_i}^2$ 乘以
$b_i C_n/((m+1)C_{n+e_i})$
就得这条关系。由[边缘方差 (5)](coupling.md#高斯反设的后果)，该密度趋于一。另一方面，两份根交错，从上述部分分式可直接看到，重根的共同因子保留。故删除前后 $T_j(h)$ 的变化至多 $C_{j,h}/m$，极化亦然。这也说明 (3) 给出 (1) 的右端。

## 四次系数与两种相关

以下箭头先只在 $m$ 固定时送热力学及格距。逐个 $t$ 的系数可直接在[内积计算 (4)](transport.md#两个有扰动的系数)中使用，因为乘回 $C_n$ 后所用磁窗全是多项式。本页的 $t$ 未除以 $\sqrt m$。记 $D_h=D(h,h)$。由
$$
               \mathbb E_m R_t R_{-t}\longrightarrow (1-t^2 G_{hh})^m
$$
比较二次、四次项得
$$
         \mathbb E_m D_h\to G_{hh},\qquad
           m\operatorname{Var}_m D_h
                         -\mathbb E_m T_4(h)\to -G_{hh}^2 .          \tag{4}
$$
确实四次系数在一份表上为 $(m^2 D_h^2-m T_4(h))/2$。

用 $U_k,V_k$ 两种读数，令
$$
     X_k=\frac{U_k-ma_k}{\sqrt m},\qquad
     Y_k=\sqrt m(V_k/\tau-a_k),\qquad
     Z_h=\sqrt m(D_h-G_{hh}).
$$
它们均值趋零。由[固定端数的矩](coupling.md#固定磁端数的矩)及同样的计算，
$$
   \begin{aligned}
       \mathbb E_m X_k^2&\to G_{kk}-a_k^2,\quad
       \mathbb E_m Y_k^2\to\frac{m}{m+1}G_{kk},\quad
       \mathbb E_m X_k Y_l\to0 .
   \end{aligned}
$$
第一式也可在 $\mathbb E_m R_s R_t$ 中将共同扰动方向换成 $k$ 并取 $st$ 系数，此时右边为 $[1+(s+t)a_k+st G_{kk}]^m$ 的相应系数。

第一种相关由同时改变两份输入的共同部分取得。写 $R_{s,t}$ 为把 $b$ 换成 $b+s b k+t b h$ 后相对 $C_n(b)$ 的比值。则
$$
   \mathbb E_m R_{s,t} R_{s,-t}
      \longrightarrow (1+2s a_k+s^2G_{kk}-t^2G_{hh})^m .
$$
左侧 $st^2$ 系数是
$-2m\mathbb E_m[U_k D_h-T_3(k,h,h)]$，
从 $\log R_{s,t}$ 的展开即得。右侧是 $-2m(m-1)a_kG_{hh}$，所以再送 $m\to\infty$ 有
$$
            \mathbb E_m X_k Z_h \longrightarrow
                           \int k L_h\,d\nu-a_k G_{hh}.              \tag{5}
$$

第二种相关由改变 $V_k$ 的分子分母取得。记
$$
        V_k(t)=\sum_i k_i b_i\frac{C_{n+e_i}(b+t b h)}{C_n(b+t b h)} .
$$
在表 $n+e_i$ 中取位置 $i$ 的根概率 $\pi_i$，上式比值相对其零点值的倍数为
$(\int(1+t\lambda)^{-1}\,d\pi_i)^{-1}$。二次系数是 $d_i(h)^2-q_i(h)$，两个量均在 $n+e_i$ 上取。故在
$$
         \mathbb E_m R_t R_{-t} V_k(t)/\tau
                     \longrightarrow (a_k+tG_{kh})(1-t^2 G_{hh})^m
$$
中比较二次。左边的系数是
$$
       -m\,\mathbb E_m[D_h V_k/\tau]
         -\frac{\mathbb E_m V_1}{\tau}
             \mathbb E_{m+1}\sum_i \mu_i k_i(q_i(h)-d_i(h)^2),
$$
最后一项用的是上节删除公式的反向。右边系数为 $-m a_k G_{hh}$，再送 $m\to\infty$ 即有
$$
             \mathbb E_m Y_k Z_h\longrightarrow
                                  -\int k(L_h-M_h)\,d\nu .         \tag{6}
$$

对任意两个测试 $k,l$，在 $\mathbb E_m(Z_h-X_k+Y_l)^2\ge0$ 中用 (4)–(6) 得
$$
 \omega_4(h)-G_{hh}^2\ge
       2\int k L_h\,d\nu-2a_k G_{hh}-G_{kk}+a_k^2
                  +2\int l(L_h-M_h)\,d\nu-G_{ll}.
$$
第一部分只用到 $k-a_k$。因 $\int L_h\,d\nu=G_{hh}$，对 $k$ 取上确界就给 $\|L_h\|_{P^{-1}}^2-G_{hh}^2$。再对 $l$ 取上确界即得 (1) 剩余的不等式。
