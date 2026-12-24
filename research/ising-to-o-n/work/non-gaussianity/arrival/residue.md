# 净一荷单侧的一阶偏差只需相邻两阶的乘积

**研究推导，待复核。** 取有限零场铁磁单位球面图，固定有限 $N\ge2$，[实横场割缝](../plateau/seamfield.md#平面副本与实高斯变量)以后的净一荷记录。以 $[\cdot]$ 表单侧未归一积分，约定加一枚正标签净荷配平。取非负非零窗 $P,q,U$，以及任一实窗 $D$。下列公式没有反射间隙要求。这里的商用于把[全方向反射](hilbert.md)推广至高荷时辨认需要控制的矩，本页只证明逐记录代数。

## 结论

置 $z=s^1+\mathrm i s^2$，对 $j\ge1$ 写
$$
     g_j(H)=\frac{[z_P^j\bar z_H^{j-1}]}{(j-1)!},\qquad
     f_j(H)=\frac{[z_P^j z_q\bar z_H^j]}{j!} .
$$
以下未注明自变量时一律取 $H=U$，撇号表示沿 $D$ 的导数。取连通侧及有贡献的记录，使各分母为正。固定 $k\ge2$，记
$$
        f=f_{k-1},\quad h=f_k,\quad
        \mathcal S_j=-(\log f_j)''\ge0,\qquad
        \Delta=\frac{g_k}f-\frac{g_{k-1}}f\frac hf .
$$
则
$$
  \boxed{\quad
       \Delta\ge0,\qquad
       |\Delta'|^2\le
            2(k-1)\Delta\frac{g_{k-1}}f\frac hf\mathcal S_k .
        \quad}                                                       \tag{1}
$$
特别
$$
 \left|g_k'-\frac{f'}f g_k
                 -\frac hf\left(g_{k-1}'-\frac{f'}f g_{k-1}\right)
                 -g_{k-1}\left(\frac hf\right)'\right|^2
       \le 2(k-1) g_k g_{k-1}\frac hf\,\mathcal S_k .                \tag{2}
$$
若 $g_k$ 远大于 $f_k$，这里仅剩 $g_k g_{k-1}$ 的乘积。三项中心修正须同时保留。并未由此将 $g_k$ 本身在反射平方中换成 $f_k$。

## 实轴不等式与三个商

沿实直线 $H=xU+D$ 记各多项式，以下一节的 $f,h,g_j$ 暂指这些多项式。由[带记录的平面荷源](../plateau/seamfield.md#每张缝的二荷锥)，在 $[\exp(-\mathrm i a z_P-\mathrm i b z_q-\mathrm i\bar z_H)]$ 上先作 $k-1$ 次 $a$ 导数。由总荷，取 $a=b=0$ 时，函数及两枚一阶偏导和混合偏导在去掉共同相位后，分别为
$$
                 g_{k-1},\quad -g_k,\quad -f,\quad h .
$$
实稳定性允许反号源在任意实 $H$ 上特化。对 $a,b$ 使用 Rayleigh 得 $g_k f-g_{k-1}h\ge0$。对开上半平面的 $x$ 则用负对数导数的虚部非负，得到 $f/g_{k-1}$ 与 $h/f$ 均将上半平面送入其闭包。这里后一商先对 $b$ 微分并置零，再对 $a$ 取负对数导数。再先作 $k$ 次 $a$ 导数得到 $h/g_k$ 的同一性质。实稳定逼近的导数在紧集上一致收敛，分母首项非零，故商可在上半平面直接取限。

所以对于 $f$ 的互异实根 $-\rho$，有
$$
     \frac{g_{k-1}}f=\sum_\rho\frac{b_\rho}{x+\rho},\qquad
     \frac hf=c x+c_0-\sum_\rho\frac{c_\rho}{x+\rho},\qquad
               b_\rho,c_\rho\ge0 .                                \tag{3}
$$
$g_k/h$ 也只有实单极点，留数非负，且无多项式项。确实沿半圆靠近极点，虚部的符号排除高阶极点且规定留数符号，多项式部分看无穷远的次数即知。

## 只读二重极点

$\Delta(x)$ 在无穷远有界，在 $-\rho$ 处的二重极点系数介于零与 $b_\rho c_\rho$ 之间。下界由实轴非负性。为证上界，在第一项中写 $g_k/f=(g_k/h)(h/f)$。两商各至多有一阶极点，留数异号，所以其乘积的二重极点系数非正。第二项用 (3) 即可。这个论证也容许 $f$ 有重根。

因此存在复数 $a,u_\rho$ 满足实轴上的恒等式
$$
        \Delta(x)=\left|a+\sum_\rho\frac{u_\rho}{x+\rho}\right|^2,
                      \qquad |u_\rho|^2\le b_\rho c_\rho .
$$
将 $\Delta$ 乘互异分母的平方积，所得非负实多项式的实根重数均偶，其余根成共轭对，取一半根得模方分解，再除回分母并作部分分式即得。恒零时取零。

恢复在 $U$ 处的记号。由齐次次数，取 $H=U+tD$ 时上式中的自变量恰换为 $x=1/t$，因而
$$
      |a|^2=\Delta,\qquad
         |\Delta'|^2\le 4\Delta(k-1)\sum_\rho b_\rho c_\rho .
$$
同理由 (3) 有
$$
       \sum_\rho b_\rho=\frac{g_{k-1}}f,\qquad
       \sum_\rho c_\rho=-\tfrac12(h/f)''
          =\frac h{2f}\left[\mathcal S_k-\mathcal S_{k-1}
                                -((\log h)'-(\log f)')^2\right]
          \le \frac h{2f}\mathcal S_k .
$$
用非负性将两份和相乘，得 (1)。展开导数后以 $g_k/f$ 上控 $\Delta$ 即得 (2)。
