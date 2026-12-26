# 零端的复频障碍要求两个角算子同时近取谱值

**研究推导，待复核。** 取三维零场自由 XY 于 $\beta_\chi$ 的 W 及[弱交换子有限相对界 (1)](../weakform/operator.md#两个结论)。写 $b=B/2$，$C$ 为算子笔的常数项，$\mathcal D=\operatorname{Dom}C^{1/2}$，范数平方 $\|v\|^2+C[v]$。由前引结论，$b$ 有自伴实现，$b:\mathcal D\to\mathcal V$ 有界，$Z_s=e^{-isb}$ 保持 $\mathcal D$。在外楔交正半径的 $x=\log R$ 坐标中，它是[楔自同构群](criterion.md#同一个楔自同构群)的作用。全局也用 $Z_s$ 表这份酉，零半径上它是 $S_{-s}^0$。

## 结论

设 $h\in\operatorname{Dom}\mathsf M$ 支在 $0<R\le1$，这里 $\mathsf M$ 为物理质量。设 $h$ 还在物理伸缩生成元的域中，在正半径上即 $h\in H^1(\mathbb R,dx;\mathcal V)$。按 $x$ 的 Fourier 变换取
$$
               \widehat h(z)=\frac1{\sqrt{2\pi}}
                   \int_{-\infty}^0 e^{-izx}h(x)\,dx
                                      \qquad(\Im z>0).
$$
对 $z=\tau-i\alpha$，$\alpha<1$，记 $d=1-\alpha$。如果不存在 $w_n\in\operatorname{Dom}C$ 的单位向量列满足
$$
             \boxed{\qquad
                \|(b+\tau)w_n\|+
                \|(C-\tau^2-d^2)w_n\|\longrightarrow0 ,
                   \qquad}                                        \tag{1}
$$
则下文的解析算子族 $L(z)$ 在该点有局部有界的解析左逆。因此 $\widehat h$ 能从上半平面延拓至任何一张接到实边的闭矩形
$$
              |\tau|\le T,\qquad 0\le\alpha\le a<1 ,
$$
只要其中每点都排除了 (1)。延拓在闭矩形的开邻域中成立。若有某闭子空间 $\mathcal W\subset\mathcal V$，$h(x)\in\mathcal W$ 几乎处处，则 (1) 可再要求 $\operatorname{dist}(w_n,\mathcal W')\to0$，其中 $\mathcal W'$ 是全部 $Z_s\mathcal W$ 的闭线性张成。

这比只用 $A_{z+i}$ 不可逆得到的限制强。$b,C$ 未知强交换，(1) 要求同一角向量在两个算子上都近取指定谱值。

## 能量保证的右端

[全局物理能量界](../weakform/energy.md#一次项产生的群在物理能量域上有界)给
$$
                  \|\mathsf M Z_s h\|\le e^{K|s|/2}\|\mathsf M h\| .
                                                                    \tag{2}
$$
确实在 $H=(k^2+\mathsf M^2)/(4p)$ 中取固定的正紧 $p$ 波包与越来越窄的 $k=0$ 邻域波包，$Z_s$ 只在重数上作用，便可消去 $k^2$。故 $h_s=Z_s h$ 在 $|s|\le1$ 上有共同质量图上界，支撑仍在 $0<R\le1$，$H^1_x$ 范数不变。

令 $P=-i\partial_x$，
$$
         A_q=q^2+2qb+C:\mathcal D\longrightarrow\mathcal D^*.
$$
这里 $\mathcal D^*$ 为反对偶。则
$$
         L(z)v=\big(A_{z+i}Z_s v\big)_{-1\le s\le1}
              \in L^2([-1,1],ds;\mathcal D^*)                      \tag{3}
$$
定义有界算子多项式，$v\in\mathcal D$。$Z_s$ 在 $\mathcal D$ 上的指数图界见[有界截断的极限](../weakform/operator.md#先截断再搬运)。在该图范数中也强连续，因原空间强连续给图弱连续，而指数界给在零处图范数上极限不增。

断言 $L(z)\widehat h(z)$ 在 $\Im z>-1$ 有全纯延拓。事实上在每个有限的 $x$ 段上按分布有
$$
       e^{2x}\mathsf M^2 h_s=A_{P+i}h_s .
$$
左边的平方只按质量能量配对读取。由[紧支形式和局域性](../atlas/pencil.md#紧支测试与局域性)，先在该段的邻域截断 $h_s$，再用 $e^x P e^{-x}=P+i$ 即得。为核对 Fourier 积分，取实光滑单位分割 $\chi_n$，在 $x\le0$ 的邻域相加为一，各支在 $|x+n|\le2$，$n\ge0$，各阶导数一致有界。每一段上 $h_s$ 的 $L^2_x(\mathcal D)$ 范数有共同上界。确实以更宽一层的光滑截断 $g_n(x)$ 乘 $h_s$，在 $R$ 上的截断斜率为 $O(e^n)$。由[径向相位的能量界](../modular/pencil.md#局部相位的精确系数)，把固定半径函数按 $e^n R$ 缩放并作 Fourier 积分，得
$$
    \|\mathsf M g_n h_s\|\lesssim \|\mathsf M h_s\|+e^n\|h_s\|.
$$
对此局部向量用[闭算子笔](../modular/pencil.md#结论)，由 $\sqrt{C[v]}\le\sqrt{A_t[v]}+|t|\|v\|$，$e^{-x}g_n h_s$ 的角图范数在 $L^2_x$ 中为 $O(e^n)$，用到了共同 $H^1_x$ 界。乘回 $e^x$ 即得。因而 $\widehat h(z)$ 在开上半平面按 $\mathcal D$ 范数收敛。

现在将 $A_{P+i}h_s$ 在每个段上用 $e^{i\bar z x}\chi_n(x)v$ 测试，$v\in\mathcal D$。质量配对给
$$
    \left\langle
        \mathsf M\big(e^{2x+i\bar z x}\chi_n v\big),
                              \mathsf M h_s\right\rangle .
$$
第一槽的质量范数由同一紧支形式至多为
$C_z e^{-n(1+\Im z)}\|v\|_{\mathcal D}$，在每个复紧集常数一致，因除去 $e^x$ 后只付一次普通导数及角图范数。按 $n$ 相加，在 $\Im z>-1$ 按 $L^2_s(\mathcal D^*)$ 紧一致收敛。上半平面中可按分布转移导数，分割之和在支撑邻域为一，故除以 $\sqrt{2\pi}$ 后就是 (3) 作用于 $\widehat h(z)$。这证明断言。特别只使用了一次质量矩，无须假定 $Z_s$ 保持 $\operatorname{Dom}\mathsf M^2$。

## 左逆失败时的共同近本征列

固定 $z=\tau-i\alpha$，$q=\tau+id$。假设 $L(z)$ 在 $\mathcal D$ 的单位球面上没有严格正的范数下界。取图单位向量 $v_n$ 使 $L(z)v_n\to0$。可取 $|s_n|\le1/2$ 使 $w_n=Z_{s_n}v_n$ 满足
$$
       A_qw_n\to0\ \text{于 }\mathcal D^*,\qquad
       \int_{-1/2}^{1/2}\|A_q Z_r w_n\|_{\mathcal D^*}^2dr\to0 .
                                                                    \tag{4}
$$
这些 $w_n$ 的图范数有共同正下界及上界。又
$$
        \Re A_q[w]\ge\tfrac12 C[w]-C_q\|w\|^2,
$$
故由 (4) 其原范数也有正下界，现将它们按原范数归一。

先令 $w'_n=(1+C)^{-1}((1-q^2)w_n-2q b w_n)$。则 $w_n-w'_n=(1+C)^{-1}A_qw_n$ 在 $\mathcal D$ 中趋零。$w'_n$ 具有一致的 $C$ 算子图界，因为 $b:\mathcal D\to\mathcal V$ 有界。以 $w'_n$ 替代 $w_n$ 再归一，(4) 保留，并有 $A_qw_n\to0$ 于原 Hilbert 空间。最后一点由 $Cw'_n=(1-q^2)w_n-2q b w_n-w'_n$ 在替换前直接相减得到。

计算
$$
 \langle Z_r w_n,A_q w_n\rangle
       -\overline{A_q(w_n,Z_r w_n)}
          =4id\langle Z_r w_n,(b+\tau)w_n\rangle .
$$
由于 $d>0$，(4) 使 $f_n(r)=\langle Z_r w_n,(b+\tau)w_n\rangle$ 在 $[-1/2,1/2]$ 上按 $L^2$ 趋零。该列一阶导数一致有界，并有共同的二分之一 Hölder 模。确实
$$
   \begin{aligned}
      \|(Z_r-1)w_n\|_{\mathcal D}^2
         &\le (e^{K|r|}-1)\|w_n\|_{\mathcal D}^2+
               2\|(1+C)w_n\|\|(Z_r-1)w_n\|\\
         &\le C'|r| \qquad(|r|\le1).
   \end{aligned}
$$
因此 $\|(Z_r-1)b w_n\|\le K'\|(Z_r-1)w_n\|_{\mathcal D}$ 也有共同上界 $C''\sqrt{|r|}$。用 $f_n'(r)=i\langle Z_r b w_n,(b+\tau)w_n\rangle$ 即得导数的连续模。故 $f_n(0), f_n'(0)\to0$，由
$$
                  \|(b+\tau)w_n\|^2=f_n'(0)/i+\tau f_n(0)
$$
得到 (1) 第一项趋零。将 $b w_n$ 换成 $-\tau w_n+o(1)$ 代入 $A_q w_n\to0$，得第二项也趋零。

如果最初把 $L(z)$ 限制在 $\mathcal D\cap\mathcal W$ 的图闭子空间，上述推导仍成立，$w'_n$ 的替换仅改变趋零的范数，故所称距离趋零。$h(x)\in\mathcal W$ 几乎处处正足以将最初的变换限制于此子空间。

## 在闭矩形上延拓

若 (1) 不成立，(3) 作为两个 Hilbert 空间间的有界算子有正下界，故在此点有有界左逆 $J$，可在闭值域上取逆再作正交投影。在充分小的复邻域，$(J L(z))^{-1}J$ 是全纯左逆。记右端的解析延拓为 $g(z)$。只要在邻域中一片开集已解出 $L(z)v(z)=g(z)$，以上左逆就给出整个邻域上的全纯解，等式由解析唯一性保留。两个解在重叠处因下界而相同。覆盖矩形并从上边的开半平面逐片延拓即得结论。
