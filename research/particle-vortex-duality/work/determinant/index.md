# 复标量单极指数的大荷展开

**研究推导，待复核。** 取[单荷高斯指数](../lattice/index.md#级数) $\Delta_m$，用无量纲磁通 $2\pi m$。这是去掉完整 Maxwell 因子后复高斯标量的逐点短距指数。先前已知[严格递增和低荷范围](../lattice/white.md#指数的严格次序)。下面给出严格凸性、两面界和大荷系数。

## 结论

设 $m=|m_{\rm 原}|$，$\eta(p)=\sum_{k=1}^\infty(-1)^{k-1}k^{-p}$。置
$$
       \alpha=\frac{\eta(3/2)}{4\pi},\qquad
       \beta=\frac{15\eta(5/2)}{32\pi^2},\qquad
       \gamma=\frac{105\eta(7/2)}{512\pi^3}.
$$
指数序列有一份严格凸的实延拓到 $m\ge0$，在 $m>0$ 有
$$
    \alpha m^{3/2}<\Delta_m<\alpha m^{3/2}+\beta \sqrt m,\qquad
            \frac{\Delta_m}{m^{3/2}}\ \text{严格递减}.
                                                                    \tag{1}
$$
且
$$
 \boxed{\quad
       \Delta_m=\alpha m^{3/2}+\beta m^{1/2}-\gamma m^{-1/2}
                              +O(m^{-3/2})\qquad(m\to\infty).
       \quad}                                                       \tag{2}
$$
实延拓只是一条数值函数，不给非整数荷定义带弦无关的单极。

## 中点和的积分表示

令 $s=m/2>0$，
$$
        f_s(z)=(s+z-\sqrt{z(2s+z)})^2 .
$$
在右半平面取正实轴上为正的根。由[中点亏损公式](../lattice/white.md#指数的严格次序)，
$$
      \Delta_m=\frac s6+\int_0^\infty f_s(x)\,dx
                                 -\sum_{j\ge0} f_s(j+1/2).         \tag{3}
$$
右端作为延拓。将 $f_s(|x|)$ 周期化，所得连续一周期函数在 $1/2$ 的值是最后一项中和的两倍。因 $f_s=O_s(|z|^{-2})$ 于闭右半平面无穷远，非零频率 $k>0$ 的系数可将正轴转向正虚轴，
$$
     2\operatorname{Re}\int_0^\infty f_s(x)e^{2\pi i k x}\,dx
             =-2\int_0^\infty \operatorname{Im} f_s(iy)e^{-2\pi k y}\,dy .
$$
原点小圆的贡献为零，因 $f_s$ 有界。虚部在零点为 $O_s(\sqrt y)$，所以系数绝对可和，且可在右侧先对 $k$ 求和。负频率系数与正频率相同。在 $1/2$ 加回零频率，得到
$$
       \sum_{j\ge0} f_s(j+1/2)
          =\int_0^\infty f_s(x)\,dx+
                    2\int_0^\infty\frac{\operatorname{Im} f_s(iy)}
                                           {e^{2\pi y}+1}\,dy .
$$
虚部为 $4sy-2\operatorname{Im}[(s+iy)\sqrt{iy(2s+iy)}]$。因 $\int_0^\infty y/(e^{2\pi y}+1)\,dy=1/48$，首项恰抵消 $s/6$。此积分由几何级数及 $\eta(2)=\pi^2/12$ 得到，后者可在 $x^2$ 的 $[-\pi,\pi]$ Fourier 级数取 $x=0$。故
$$
     \Delta_m=4\int_0^\infty
       \frac{\operatorname{Im}\big[(s+iy)\sqrt{iy(2s+iy)}\big]}
            {e^{2\pi y}+1}\,dy.                                    \tag{4}
$$
以 $s=0$ 取极限得零，因根在该处为 $iy$，在 $0\le s\le1$ 可用 $C(1+y)^2$ 控制分子。

## 凸性和展开

在 $s>0$ 的紧段上可对 (4) 求两次导数。方括号的二阶导数为
$$
             \sqrt{iy}\,\frac{3s+iy}{(2s+iy)^{3/2}} .
$$
对 $y>0$，其幅角以 $u=s/y$ 写为 $\tfrac32\arctan(2u)-\arctan(3u)$，从零严格增加至 $\pi/4$，因为导数是 $3/(1+4u^2)-3/(1+9u^2)$。故虚部严格正。

置 $H(t)=\operatorname{Im}[e^{i\pi/4}(1+2it)(1+it)^{1/2}]$。由 (4)，
$$
       m^{-3/2}\Delta_m=2\int_0^\infty
                        \frac{\sqrt y\, H(y/m)}{e^{2\pi y}+1}\,dy . \tag{5}
$$
在 $t\ge0$，
$$
      H''(t)=-\operatorname{Im}
           \left[e^{i\pi/4}\frac{7/4+3it/2}{(1+it)^{3/2}}\right]<0 .
$$
括号内的幅角 $\pi/4+\arctan(6t/7)-\tfrac32\arctan t$ 严格递减至零，直接求导可见。又 $H(t)=2\sqrt t+O(t^{-1/2})$ 在无穷远成立，所以 $H$ 严格递增。于是 $H(0)<H(t)<H(0)+tH'(0)$ 对 $t>0$ 成立。用
$$
  H(t)=\frac1{\sqrt2}\left(1+\frac52 t-\frac78 t^2\right)+O(t^3),
  \qquad
  \int_0^\infty\frac{y^{p-1}}{e^{2\pi y}+1}\,dy
                       =\frac{\Gamma(p)\eta(p)}{(2\pi)^p}
                    \quad(p>1)
$$
代入 (5)，给出 (1)–(2)。余项界可取全半轴，小于一用 Taylor 式，大于一直接用增长上界。此法同样允许展开到任一固定阶。
