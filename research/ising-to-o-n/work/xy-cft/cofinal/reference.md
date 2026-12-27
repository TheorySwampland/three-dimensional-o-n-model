# 在一个较粗的参考态上测量相对熵的余项

**研究推导，待复核。** 模型无关的矩阵结论。$f$ 和 $g$ 为同一有限维空间上的态，要求 $f$ 在 $g$ 参考下有[反向小概率上盖 (1)](reverse.md#结论)，即对任意 $0\le E\le1$，
$$
           g(E)\le C\exp\{-c(\log(1/f(E)))^\beta\},
                  \qquad 0<\beta<1 .                                \tag{1}
$$
本页只需两态共同支撑的情形，在其上计算。$\sigma$ 为同一支撑上任意第三态。不要求 $\sigma$ 对 $f$ 或 $g$ 有序上界。

## 结论

记
$$
          d=\|g^{-1/4}(\sigma-f)g^{-1/4}\|_2.
$$
则当 $0<d\le1/2$，
$$
       \boxed{\qquad
          D(\sigma\Vert f)
              \le C' d\,\exp\{-c'(\log(1/d))^\beta\} .
             \qquad}                                                \tag{2}
$$
常数只用 (1) 的三项参数，不依赖阶数。$g$ 可是真空边缘乘积，$f$ 为联合真空，不要求边缘在投影后的新态中保持。特别，判据只用 $g$ 的四分之一次幂，未直接对 $f$ 取逆。

## 加入一小份参考态

用 $R(s)$ 表示 $C_1\exp(-c_1\log^\beta(1/s))$ 型上界，常数在各步可变。取 $A_s=f+s g$，$0<s\le1/2$。有
$$
        s\|A_s^{-1/4}g A_s^{-1/4}\|_2^2
          =\operatorname{Tr}g\,E_s\le R(s),
       \qquad E_s=s A_s^{-1/2}g A_s^{-1/2}.                          \tag{3}
$$
因为 $E_s$ 是正收缩，且 $\operatorname{Tr}f E_s\le\operatorname{Tr}A_s E_s=s$，可直接用 (1)。这是把靠近 $f$ 小谱的部分留给反向估计。

令 $B_s=\log A_s-\log f\ge0$。按对数的预解积分和
$(\log x-\log y)/(x-y)\le(xy)^{-1/2}$，
$$
     \frac{d}{ds}\operatorname{Tr}g B_s
         \le \|A_s^{-1/4}g A_s^{-1/4}\|_2^2
         \le R(s)/s .
$$
因此 $\operatorname{Tr}gB_s\le R(s)$，因为 $\int_{\log(1/s)}^\infty e^{-c t^\beta}dt$ 仍有这样的上界。

## 两侧夹权的对数差

实际有
$$
                       \|g^{1/4} B_s g^{1/4}\|_2\le R(s).           \tag{4}
$$
先对 $A=f$ 或 $A=A_s$，考虑
$$
              Z_t(A)=\frac{A^{it}g^{-it}-1}{it}\quad(0<t\le1).
$$
用相对模谱在向量 $\sqrt g$ 上的普通二范数，
$$
    \|[Z_t(A)-(\log A-\log g)]\sqrt g\|_2\le C t .
$$
确实 $\Delta_{A,g}^{it}\sqrt g=A^{it}g^{-it}\sqrt g$，由 $|e^{ix}-1-ix|\le x^2/2$ 只须四次相对对数矩。$f$ 由[反向模谱 (4)](reverse.md#从检验转成模谱)给出，$A_s/(1+s)\ge (2/3)f$ 也有相同上盖，再加回有界标量即可。

记 $Z=Z_t(A_s)-Z_t(f)$，$\|Z\|\le2/t$。一般有
$\|g^{1/4} T g^{1/4}\|_2\le\|T\sqrt g\|_2$ 对自伴 $T$，但不能直接把它用于非自伴的 $Z-B_s$。改用以下一侧截断。由相同相对谱二次矩，$\|B_s\sqrt g\|_2\le C$。保留一份未截的正 $B_s$，另一份换成 $Z$，得
$$
 \begin{aligned}
   \|g^{1/4}B_s g^{1/4}\|_2^2
       &=\operatorname{Tr}[(\sqrt g B_s\sqrt g)Z]
                 +\operatorname{Tr}[(B_s\sqrt g)(B_s-Z)\sqrt g]\\
       &\le (2/t)\operatorname{Tr}g B_s
              +\|B_s\sqrt g\|_2 \|(B_s-Z)\sqrt g\|_2 .
 \end{aligned}
$$
末行取两项的绝对值上界。首项因 $\sqrt g B_s\sqrt g$ 正，次项用二范数 Cauchy。取 $t$ 为 $\operatorname{Tr}gB_s$ 的平方根与一之小，得 (4)。

## 回到真实相对熵

置 $f_s=A_s/(1+s)$。由[对数 Hessian 的二次上盖](filter.md#补片相对熵的对称估计)，
$$
 \begin{aligned}
       D(\sigma\Vert f_s)
       &\le \|f_s^{-1/4}(\sigma-f_s)f_s^{-1/4}\|_2^2\\
       &\le C\big[d^2/s+s R(s)\big].
 \end{aligned}
$$
确实将 $\sigma-f_s$ 写成 $(\sigma-f)+s(f-g)/(1+s)$，首项用 $A_s\ge s g$，再一项的 $g$ 部分用 (3)，其 $f$ 部分由 $A_s\ge f$ 只收 $O(s^2)$。夹权估计均由逆平方根的算子单调性和二范数计算得到。

因此
$$
  \begin{aligned}
     D(\sigma\Vert f)
       &=D(\sigma\Vert f_s)-D(f\Vert f_s)
                     +\operatorname{Tr}(\sigma-f)B_s\\
       &\le C[d^2/s+(s+d)R(s)] .
  \end{aligned}
$$
取 $s=d\exp(c_2\log^\beta(1/d))$，其中 $c_2>0$ 小于末式指数常数的四分之一。当 $d$ 充分小时 $\log(1/s)\ge \frac12\log(1/d)$，得 (2)。$d$ 在剩下的紧区间内可用固定 $s$。此证不需要 $\log A_s$ 同 $\log f$ 交换。
