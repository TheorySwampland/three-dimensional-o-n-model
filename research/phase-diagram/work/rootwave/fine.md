# 同面场小一幂时的三维偏移谱

研究推导，待复核。沿用[时间频带](band.md)的设定。$N\ge3$，有序点，平面偏移 $\mu=cr$，$c>0$ 固定，$h=r^{2+\delta}$，$\delta>0$ 充分小。平面外一根轴的二点为 $F_{cr,h}$，写
$$
         S_c^r(p)=r^2\widehat F_{cr,h}(rp),\qquad
                  A=m^2/\rho,\qquad\lambda=m/\rho.
$$

## 结论

对任意 $W\in L^1(\mathbb R^3)$，
$$
 \boxed{\qquad
      \int |W(p)|\left| S_c^r(p)-\frac A{|p|^2+c^2}\right|\,d^3p
                       \longrightarrow0 .
       \qquad}                                                      \tag{1}
$$
这里不要求 $S_c^r$ 在原点值收敛。与[固定比例情形](yukawa.md)相比，重要的是在 $h/r^2$ 以固定小幂趋零时仍能检验按体积平均的二点。$\delta$ 可固定到满足[时间频带的有限盒估计](band.md#普通图的频带指数矩)且小于 $1/1000$。

## 上界

固定 $p\ne0$，令 $k=rp$。对每个 $r$ 可先作任意精确的有理周期格频逼近。用[正交场波的展开及分配 (3)、(4)](yukawa.md#给正交场波分配幅度)。在该文记号中令 $v=r^\delta$，取任意固定的实 $a,b$ 和 $\eta=4^{-l}$，$l\ge1$，满足 $(1-\eta)a+\eta b=1$。把场波 $h v\cos(k\cdot x) U$ 分成 $a,b$ 两份后，
$$
     S_c^r(p)\le (1-\eta)a^2 S_0^r(p)
                            +\eta b^2 S_{c/\sqrt\eta}^r(p)+o(1).
                                                                    \tag{2}
$$
其中 $S_0^r$ 也是同样的真实正场谱。确实将压强以 $v^2 h^2/(4r^2)=r^{2+4\delta}/4$ 除过后，零波幅处的 Hölder 余量是 $o(1)$，由[倍增和无场余项 (1)](dyad.md#结论)使原始余量至多 $O_{\eta,c,\epsilon}(r^{3-\epsilon})$。四阶余量 $O(h v^4)$ 也足够小。对 $p$ 的任一避开原点的紧集，有
$$
     S_0^r(p)=\frac A{|p|^2+\lambda h/r^2}+o(1).
                                                                    \tag{3}
$$
这是[增宽频带 (3)](../thermal/correction.md#一条频率较大的腿)在 $R=h^{-1/2}$、缩放频率 $P=rp/\sqrt h=r^{-\delta/2}p$ 处的二阶式，原缩放误差 $O(R^{-1+1/16})$ 乘 $r^2/h$ 仍趋零。

$S_c^r$ 一致有界。取任意弱星聚点 $S_c$。在 (2) 中对 $p'$ 先用[频带上界 (1)](band.md#结论)，再对 $p_1$ 作有界支配，即对任意避开原点紧支的非负权可用
$$
     S_c(p)\le (1-\eta)a^2\frac A{|p|^2}
                       +\eta b^2\frac A{p_1^2+c^2/\eta}
                          \qquad\text{几乎处处}.
$$
对可数稠密的 $a$ 同取后再作极小化，得上界 $A/[(1-\eta)|p|^2+\eta p_1^2+c^2]$。送 $l\to\infty$ 即得目标的弱上界。

## 下界

沿用[未偏移试验记录 (5)、(6)](yukawa.md#反向使用一份未偏移记录)，取固定实数 $a$、$v'=a v$，以及时间格频 $q$ 对应的缩放频率
$$
                   d=q/\sqrt h=r^{3\delta}.
$$
以下对固定 $p\ne0$ 证明该文 (6) 的右侧在体极限后至少为
$$
       \rho-\frac{\rho}{2}
          \left(\frac{\lambda}{\lambda+|P|^2}\right)^2 (v')^2
                                           -o(r^{4\delta}).          \tag{4}
$$
体极限后按固定 $r$ 的频率连续性即可选取所列格频。

与[两枚慢角波](yukawa.md#两枚慢角波)一样，把场角曲率正余弦之和除以 $h$，对 $v'$ 作 Taylor 展开。现在保留到十二阶。锥管余项除以 $d^2$ 后至多 $C_a v^{14}/d^2=O_a(r^{8\delta})$。所有保留的系数只含固定阶格频腿，因 $|P|+d=o(R^{1/4})$，可用上述增宽频带式把它们换为变分系数。总误差除以 $d^2$ 后至多 $C_a R^{-1+1/16}/d^2=o(r^{4\delta})$。

说明变分系数中的大频率。记 $f(y)=\cos(P\cdot y)$，驻点在 $X,U$ 平面，写成 $(\cos\theta,\sin\theta)$。其角满足
$$
         (-\Delta+\lambda)\theta
           =\lambda[v'f\cos\theta+\theta-\sin\theta].
$$
一次项为 $b_P v'f$，$b_P=\lambda/(\lambda+|P|^2)=O_p(r^\delta)$。其余只有正奇次幂，任一固定奇次 $j$ 的各 Fourier 系数是 $O_j(b_P^j)$。确实右端是 $P$ 的奇倍频，不含零项，求逆给至多 $b_P$ 的因子。对 $v'f\cos\theta$ 中的低阶项用归纳即得，对 $\theta-\sin\theta$ 还有一份额外的小因子。故在保留的阶数上，$w^2=\cos^2\theta$ 满足
$$
     \operatorname{Av} w^2=1-b_P^2 (v')^2/2+O_{a,p}(r^{8\delta}),
     \qquad
     w^2-1=O_{a,p}(r^{4\delta}),\qquad
     |\nabla w^2|=O_{a,p}(r^{7\delta/2}).
$$
这里各误差也界住相应固定截断中非主项的 Fourier 绝对系数和。

在[角变分 (8)](yukawa.md#两枚慢角波)中，分别用 $b=\cos(d y_1)$、$\sin(d y_1)$。代入角位移等于 $b$ 时，两份值之和除以 $d^2$ 正是 $\rho\operatorname{Av} w^2$。极小化时要扣
$$
    \operatorname{Av}\big[D_b(-\rho\operatorname{div} w^2\nabla+m w)^{-1}D_b\big],
                  \qquad D_b=-\rho\operatorname{div}(w^2\nabla b).
$$
其固定阶展开在除以 $d^2$ 后至多 $C_{a,p}(d+r^{7\delta/2})^2$。确实 $D_b/d$ 的系数和已经至多 $C_{a,p}(d+r^{7\delta/2})$。逆算子的中间各插入用 $(-\rho\Delta+m)^{-1/2}$ 在两边夹住，两侧各有至多一次梯度，算子范数由 $w^2-1,w-1$ 的相应系数上界控制，不损失 $P$ 的幂次。这就证明 (4)。

将 (4) 代回试验式。未偏移场项在 $v'$ 处取切线，用该波的二阶式，余项 $O_a(h v^4)$。扣去同面均匀场 $\mathcal P(cr,h)$ 时仍按上节处理 $O(r^{3-\epsilon})$。除以 $v^2 h^2/(4r^2)$ 后，(4) 中第二项的贡献使用
$$
        \rho\,\frac{r^4}{h^2} b_P^2
                         \longrightarrow\frac{A}{|p|^4}.
$$
得到对每个 $p\ne0$，
$$
    \liminf_{r\downarrow0} S_c^r(p)
             \ge (2a-a^2)\frac A{|p|^2}
                                   -c^2 a^2\frac A{|p|^4}.
$$
取 $a=|p|^2/(|p|^2+c^2)$ 即为所需逐点下界。故负部由有界支配趋零，结合弱上界，正部也在任何给定可积权下趋零，得 (1)。
