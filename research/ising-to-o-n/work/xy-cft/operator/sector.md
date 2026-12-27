# 多项式熵下的端点低阶矩

**研究推导，待复核。** 使用[两孔相位检验](phase.md)和[算子范数交织](strip.md)，双层直接取在 $\pm s$，两端读有界局部磁角。$P_t=e^{-tH}$，$v$ 为模一角乘子，按[局部对易 (2)](phase.md#两层倾斜)在两处均有固定的实时间余量。$W_s\ge0$ 可读两层，允许无限分割，记 $r_s^\pm=E[W_s\mid\mathcal G_{\pm s}]$ 为对各自**完整**面芽的行和。

## 结论

设 $M\ge1$，有
$$
       E[W_s\log^+ W_s]\le C s^{-M},\qquad
       \sup_s\max_\pm\|r_s^\pm\|_p<\infty,\qquad
                p>\frac{2}{1+\sin(\pi/(2M))}.                     \tag{1}
$$
则
$$
       \boxed{\quad E[W_s|v(-s)-v(s)|^2]\longrightarrow0 .\quad}   \tag{2}
$$
例如 $M=2$ 时 $p>4-2\sqrt2$ 足够。该结论只给定量要求，未证明[实际插入的局部投影](../clock/plate.md#一份真实转移与一份插入)满足 (1)。两层密度相对法向改变的一类熵上界见[位置得分 (5)](../interior/shift.md#改用任意参考概率)。

## 复时间的收缩角

只需 $1<p<2$，令 $r=p/(p-1)$。有
$$
      \|P_z\|_{L^r\to L^r}\le1
         \qquad\big(|\arg z|\le\pi/2-\beta,\quad
                              \sin\beta=1-2/r\big).                \tag{3}
$$
给出证明以固定角度。对 $\epsilon>0$ 先用 $H_\epsilon=(I-P_\epsilon)/\epsilon$。任意 $L^r$ 函数 $f$，$\int |f|^{r-2}\bar f\,H_\epsilon f$ 在相对实轴的闭角 $\beta$ 中。确实以两端的对称联合律写成差积，单项除正因子外为
$$
           (\overline{A(u)}-\overline{A(v)})(u-v),
                      \qquad A(u)=u|u|^{r-2}.
$$
将 $A$ 在复平面当作二维实函数，沿线段积分其导数。导数的两个特征值是 $|u|^{r-2}$ 乘 $1,r-1$。故沿任意非零方向所成角的正切至多 $(r-2)/(2\sqrt{r-1})=\tan\beta$，以两特征方向上的分量直接优化即可。由此沿 (3) 内射线对 $e^{-zH_\epsilon}f$ 的 $r$ 次范数微分，导数非正。再按二范数谱收敛和 Fatou 得 (3)。在开角内的紧子角上，作用到固定有界函数时在原点按 $r$ 范数强连续，由二范数收敛及稍大指数的 (3) 插值。

## 先在实时间截取，再转积分线

在 (1) 的严格余量内选参数
$$
     M<M_1<\kappa,\qquad
     \beta<\theta<\frac{\pi}{2\kappa},\qquad
                         M_1<\alpha\kappa,\quad 0<\alpha<1.
$$
截断 $W_s$ 于 $m_s=\exp(s^{-M_1})$，所失一阶质量 $O(s^{M_1-M})$，行和界保持。下文暂仍记截断后的权为 $W_s$。置 $l=s^\alpha$，选 $0<c<\pi/4$ 及对易余量 $a>0$，用
$$
  g_s(z)=\frac{C_s}{l}
     \exp\left[-\left(1+(z/l)^2\right)^{\kappa/2}\right]
     \exp\left[-e^{-c a/(2s)}\cosh(c z/s)\right] .                  \tag{4}
$$
第一因子用主支，$|\Im z|\le 2s$ 时无切口，$C_s>0$ 使实轴积分一，有正有限极限。水平线上绝对积分一致有界，平移 $\pm is$ 后仍为近似恒等核。最后一因子使 $|\Re z|\ge a$ 部分的积分小于任意 $\exp(-s^{-b})$，$b$ 固定。故对两层分割算子 $L_s$ 和 $V=v^*$，按[解析移位 (5)–(7)](strip.md#解析移位)有
$$
     \|V_{s,+}L_s-L_s V_{s,-}\|\to0,\qquad
       V_{s,\pm}=\int g_s(x\pm is)e^{-ixH}V e^{ixH}\,dx .            \tag{5}
$$
只需 $m_s$ 的上界，不要求相对误差。若权不限分割数，按该文末段取极限。

现固定 $\epsilon>0$ 及有界函数 $f$。对任一符号有分解
$$
         V_{s,\pm}P_\epsilon f
             =u_s+e_s,\qquad
             \|u_s-V P_\epsilon f\|_r\to0,\quad
                            m_s\|e_s\|_2\to0 .                     \tag{6}
$$
对此不能仅用 $V_{s,\pm}$ 的二范数有界性。取 $d>0$ 充分小，$d<a/4$ 且 $d\ll\epsilon$。对 $|x|\ge d$，(4) 第一因子使实线尾的绝对积分至多 $C_d e^{-c_d/l^\kappa}$。在 $0\le x\le d$ 内把积分改沿 $z=t e^{-i\theta}$，$0\le t\le d$，另加半径 $d$ 的圆弧。负半轴用关于虚轴的镜像。在两只扇形内
$$
                 e^{-izH} V P_{\epsilon-iz} f
$$
按二范数有界且在内部全纯，因 $\Im z\le0$ 且 $\epsilon+\Im z>0$。两圆弧上 (4) 的第一因子仍有 $C l^{-1}e^{-c_d/l^\kappa}$ 的上盖，因 $\kappa\theta<\pi/2$；第二因子在两扇形内一致趋一，因 $|\Re z|\le d$。这里 (4) 取值于 $z\pm is$，离开原点的两条转向线及圆弧均不穿第一因子的虚轴切口。尾和圆弧合成 $e_s$，满足 (6)。

在转向线上，$|\arg(iz)|=\pi/2-\theta<\pi/2-\beta$，$\epsilon-iz$ 也在同一开角中。$V$ 是模一乘子，故 (3) 给 $r$ 范数的一致上盖，且向原点趋近时向量按 $r$ 范数趋于 $V P_\epsilon f$。核的绝对积分一致有界并集中到原点，积分趋一，后者只须对常数用同一移线。实部 $|\Re z|$ 在 $O(l)$ 时直接以 $C/l$ 上盖，超过充分大倍数 $l$ 时按 $\exp(-c(|z|/l)^\kappa)$ 积分。这证明 (6)。对 $V_{s,\pm}^*$ 亦成立。

## 撤去两端固定的预热

在 (5) 左右以 $\Omega$ 和 $\zeta=P_\epsilon v\Omega$ 作测试。由于 $\Omega=P_\epsilon\Omega$，两处都可用 (6)。具体地，$L_s\zeta$ 与 $L_s^*\Omega$ 按绝对值至多两份行和，因为 $|\zeta|\le1$。$r$ 范数误差用 (1) 的 $p$ 次界，$e_s$ 用 $\|L_s\|\le m_s$。于是
$$
                  \langle\Omega,(V L_s-L_s V)\zeta\rangle\to0 .
$$
把 $\zeta$ 换回 $v\Omega$ 的误差由两倍行和 $p$ 次界乘 $\|(P_\epsilon-I)v\Omega\|_r$ 上盖，因 $v$ 为模一乘子。先送 $s\to0$ 再送 $\epsilon\downarrow0$，并撤去权的截断，即得 (2)。

同一证明适用于带号权，要求在 (1) 用绝对值的行和及绝对值乘正对数。若只读固定 $s$ 下有界的带号行和而不控制其绝对值版本，则仍可使用[二范数交织](strip.md#结论)，这里的低阶矩论证没有给出同样的推广。
