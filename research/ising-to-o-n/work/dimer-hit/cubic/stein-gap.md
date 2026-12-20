# 角度 Stein 核的凹性与二阶方差界

## Stein 核凹性

令 $d\ge2$，$x\in(0,2)$，$\nu$ 的密度为
$$
     p(x)=\mathrm{const}\cdot [x(2-x)]^{d/2-1}K(x).
$$
角权 $K$ 取[一般角权](general-tilt.md#结论)给定的类，也允许常数角权。令 $m=E_\nu x$，
$$
     \tau(x)=\frac{1}{p(x)}\int_0^x(m-y)p(y)\,dy,\qquad
                      W(x)=p(x)\tau(x).
$$
则 $\tau$ 为凹函数。

只需处理有限个根与指数因子，因 $\tau$ 在内部逐点收敛。写 $L=\log p,\ A=-L''$，先设 $A>0$。由
$$
             A=\frac{d/2-1}{x^2}+\frac{d/2-1}{(2-x)^2}
                            +\sum_i \frac{c_i}{(x+r_i)^2}
$$
可知 $D=A^{-1/2}$ 凹。确实 $A$ 是若干正仿射函数的负二次幂的非负组合，两次求导再用 Cauchy 即有 $3(A')^2\le2 A A''$。

由 $\tau'+L'\tau=m-x$ 再作两次微分，
$$
             (p\tau'')'=2p\sqrt A\,(\tau/D)' .                        \tag{1}
$$
若 $d>2$，左右端点均有 $p\tau''\to0$。因为在每个端点，$\tau$ 是到端点距离乘以光滑函数。这可在定义的积分中按距离作比例换元看出，右端则改用从 $x$ 至二的积分。

若 $d=2$，左右端点有
$$
        \tau''(0)=-1-mH(0),\qquad \tau''(2)=-1+(2-m)H(2),
                            \qquad H=(\log K)' .
$$
两者均非正。后者可用 $U=2-x$ 的密度与参数 $H(2)$ 的指数律比较。前者除以后者在 $(0,2)$ 上不增，在 $U>2$ 为零，故 $E U\le1/H(2)$。$H(2)=0$ 时直接成立。

若 $\tau''>0$ 有一个连通区间，则 $p\tau''$ 在该区间两端为零，故由 (1)，$\tau/D$ 的导数必先有一个严格正值，后有一个严格负值。这在 $\tau''>0$ 时不可能，因为 $\tau'D-\tau D'$ 的导数 $\tau''D-\tau D''$ 严格正。于是 $\tau$ 凹。剩下 $A=0$ 由逼近或直接求积得出。

## 二阶方差界

置 $v=\operatorname{Var}_\nu x$。对每个实 $C^1$ 函数 $f$ 都有
$$
 \boxed{\quad
   \int_0^2 W(f')^2\ge
              2\operatorname{Var}_\nu f
                    -\frac{\operatorname{Cov}_\nu(x,f)^2}{v} .\quad}  \tag{2}
$$
这比直接的带权方差界多控制了 $f$ 在 $\{1,x\}^\perp$ 上的投影模平方。

先取 $d\eta=W\,dx/v$。由 $W'=(m-x)p$，对任意光滑 $u$ 及
$\psi=x-m-\tau'$ 有
$$
    E_\eta\psi=0,\qquad E_\eta[\psi u]=E_\eta[\tau u'] .
$$
因 $\tau$ 凹，$\psi-x$ 不减。取上区间的指示函数得
$$
    E_\eta[(x-E_\eta x)\mathbf1_{x>s}]
       \le E_\eta[\psi\mathbf1_{x>s}]
       =\tau(s)\,W(s)/v .
$$
左侧是 $\eta$ 的协方差积分权。故
$\operatorname{Var}_\eta u\le E_\eta[\tau(u')^2]$。这里仅用双份方差表示及
$(u(y)-u(x))^2\le(y-x)\int_x^y(u')^2$，$x<y$。

减去常数及一次函数后只需证明 $f\perp1,x$ 时的 (2)。这是因为
$\int W f'=\operatorname{Cov}_\nu(x,f)$，两边对仿射部分完全相等，交叉项都为零。先设 $f$ 光滑，取
$$
          h'(x)=-\frac{\int_0^x f(s)p(s)\,ds}{W(x)} .
$$
由端点的同一比例换元知 $h'$ 光滑至边界，且
$$
        f=-(W h')'/p=(x-m)h'-\tau h'',\qquad
              \int W h'=\operatorname{Cov}_\nu(x,f)=0.
$$
两次分部积分给出
$$
   E_\nu f^2=\int W h' f'
            =\int W(h')^2+\int W\tau(h'')^2
            \ge2\int W(h')^2 .
$$
第二个等号可直接把 $f$ 的式子求导，并用 $(W\tau)'=W(\tau'+m-x)$。不等号应用上面的 $\eta$ 方差界。再对 $\int W h'f'$ 作 Cauchy 即得 (2)，由光滑逼近延伸到 $C^1$。

## 高阶梯度的推论

设 $\mathcal L u=(x-m)u'-\tau u''$。上面的证明还给出带指标版本。令 $p_j$ 为 $\tau^j p$ 归一化后的密度，
$$
           \mathcal L_j u=(x-m-j\tau')u'-\tau u'' .
$$
分部积分与导数交换给
$$
      (\mathcal L_j u)'=\mathcal L_{j+1}u'+(1-j\tau'')u' .
$$
因此对 $j\ge0$ 与光滑 $u$ 都有
$$
    \int(\mathcal L_j u)^2 p_j
      =\int\big[\tau^2(u'')^2+(1-j\tau'')\tau(u')^2\big]p_j
      \ge\int\tau(u')^2 p_j .
$$
此处没有把高阶本征函数预设为多项式。一般角权下作用于一次函数以外的多项式未必保持次数。
