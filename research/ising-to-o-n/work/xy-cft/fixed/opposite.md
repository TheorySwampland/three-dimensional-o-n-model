# 两只整锥的模酉互逆

**研究推导，待复核。** 取[同一物理网的射线等式及圆盘四角](ceiling.md)，使用[盘模对数的反演 (1)](inverse.md#结论)和[整锥分离及局部速度](../armmotion/future.md)。不使用 W。以下把局部真空向量上的一阶等式传到全部模酉。所用的解析向量来自两端的单侧指数尾，并未预设两份生成元有共同核心。

## 结论

$V_\pm$ 表以零为尖的开未来锥、过去锥，$D_\pm=-(2\pi)^{-1}\log\Delta_{\mathcal F(V_\pm)}$，另记 $D=D_+$，$V(r)=e^{irD}$，$U(z)=e^{izH}$。则在全部物理空间有
$$
              \boxed{\qquad D_+=-D_- .\qquad}                       \tag{1}
$$
给 $D_\rho=D(-\rho,2\rho)$ 的任一真空图向量
$$
    (\xi,\xi^\sharp)\in
        \overline{\{(A\Omega,A^*\Omega):A\in\mathcal F(D_\rho)\}},
       \qquad B=\|\xi\|+\|\xi^\sharp\|,
$$
有绝对常数 $c_*,C_*>0$，使
$$
       \boxed{\qquad
       \|e^{\sigma|D|}U(z)\xi\|\le C_* B
       \qquad\left(
          |z|\le 2\rho,\quad \operatorname{Im}z>0,\quad
          0\le\sigma\le c_*\operatorname{Im}z/\rho\right).
                   \qquad}                                         \tag{2}
$$
这条带宽随热时间线性趋零。后文[局部伸缩](scale.md)只需这一速度。

## 局部图内重复求导

称上述图向量双向光滑，若 $\xi,\xi^\sharp$ 均在每个 $H^j$ 的域内。任一开双锥内都有真空像稠密的此类向量，只须在稍小双锥内取算子作光滑紧支时间平均。对双向光滑图向量，有
$$
    D_+\xi=-D_-\xi,\qquad
        (iD\xi,iD\xi^\sharp)\text{ 是每个 }D_{\rho'}\,
              (\rho'>\rho)\text{ 的双向光滑图向量}.                 \tag{3}
$$
首式由[两端的局部速度](../armmotion/future.md#真实局部速度)。为证第二项，取 $\rho<R-s<R+s<\rho'$，$s>0$。记
$$
     K_{\pm}=-(2\pi)^{-1}
                \log\Delta_{\mathcal F(D(\pm s-R,2R))}.
$$
由[反演 (1)](inverse.md#结论)及整锥读数，在这类向量上
$$
     K_\pm[\xi]=bR-q(\pm s)/R,\qquad D[\xi]=-q'(0),\qquad
               D\xi=\frac{R}{2s}(K_+-K_-)\xi .                      \tag{4}
$$
向量恒等式用共同稠密线性域上的极化，各项均为算子域向量，见[热尾到实轴 (3)](../armmotion/heat.md#直到实轴)。$D$ 项也可直接用两只固定盘的[差式 (4)](../armmotion/future.md#真实局部速度)代入。对 $\xi^\sharp$ 同样成立。两个盘均含 $D_\rho$，且都在 $D_{\rho'}$ 内。每只盘的模酉保持该盘的两槽真空图，故沿实参数求导给 $(iK_\pm\xi,iK_\pm\xi^\sharp)$ 仍在该图内。取差得 (3) 所需的图包含。

为核实光滑性，在上述两盘内保留一个共同的稍大源盘 $D_{\rho_1}$，$\rho<\rho_1<R-s$。小 $t$ 时 $U(t)\xi$ 与 $U(t)\xi^\sharp$ 同时在其图内，并按两槽范数和任意有限个 $H^j$ 范数光滑，导数仍在图内。由同一[实轴界 (3)](../armmotion/heat.md#直到实轴)，$K_\pm$ 在这份双向光滑图上由两槽范数及某个有限 $H^j$ 范数连续控制，故 $D U(t)\xi$ 由 (4) 光滑。用[整锥平移 (5)](../armmotion/future.md#伸缩与限制)
$$
                  U(t)D\xi=D U(t)\xi-t U(t)H\xi
$$
得到 $D\xi$ 为 $H$ 光滑向量，对 $\xi^\sharp$ 也成立。于是 (3) 可任意有限次重复，有限多个中间半径均可取在 $(\rho,\rho')$ 内。特别
$$
   D_+^j\xi=(-D_-)^j\xi,\qquad
       ((iD)^j\xi,(iD)^j\xi^\sharp)
                   \text{ 在每个 }D_{\rho'}\text{ 的真空图内}.      \tag{5}
$$

## 单侧指数尾和奇数矩

对 $z=t+iu,\ u>0$，置 $\eta=U(z)\xi$。若 $\xi$ 双向光滑，则
$$
                D_+^j\eta=(-D_-)^j\eta\qquad(j\ge0).               \tag{6}
$$
确实两群 $e^{irD_+},e^{-irD_-}$ 均将 $U(z)$ 共轭至 $U(e^rz)$，正向由[整锥伸缩](../armmotion/future.md#伸缩与限制)，反向由时间反演，因反酉令指数中的 $i$ 取负。对实 $r$，$U(e^rz)$ 算子范数光滑，故在零处对 $U(e^rz)e^{irD_+}\xi$ 和 $U(e^rz)e^{-irD_-}\xi$ 求导，由 (5) 即得。

先不使用 (1)。对任意局部图向量，设 $E_\pm$ 是 $D_\pm$ 的谱测度，则 $N>0$ 时
$$
      \|E_\pm((-\infty,-N])\eta\|
                    \le B e^{-\pi N\omega_\pm(z)},\qquad
        \omega_\pm(z)=\frac1\pi\int_{\pm v>\rho}
                        \frac{u\,dv}{(v-t)^2+u^2}.                  \tag{7}
$$
因 $U(v)\xi$ 在 $\pm v>\rho$ 时属于相应整锥的图，有
$\|e^{-\pi D_\pm}U(v)\xi\|=\|\xi^\sharp\|$。对投影后的有界上半平面解析函数用两常数定理即得 (7)。只用一条时间轴，不必再择空间方向。若 $|z|\le2\rho$，积分中取 $3\rho<\pm v<4\rho$ 就有 $\omega_\pm(z)\ge c u/\rho$。

对双向光滑向量的 $\eta$，记两份谱分布为 $\mu_\pm$。由 (6)，每个正奇数 $j$ 都有
$$
      \int_{(0,\infty)} x^j\,d(\mu_++\mu_-)(x)
         =\int_{(-\infty,0)} |x|^j\,d(\mu_++\mu_-)(x).
$$
右边有小正指数矩，由 (7) 即得。因此将各正奇数矩按 $\sinh(\epsilon |x|)$ 的非负幂级数加总，两份正尾也有小正指数矩。这里 $\epsilon$ 可依 $z,\rho$。故 $\eta$ 对两个生成元都是解析向量。由 (6) 两条酉轨道在零点同 Taylor 级数，在全实轴各自解析，遂处处相等。固定任意 $z$，此类 $\eta$ 仍稠密，因为 $U(z)$ 有稠密像。由此证明 (1)，包括自伴域的等同。

现在对任意局部图向量，将 (7) 的两条尾直接并用。若 $|z|\le 2\rho$，
$$
        \|\mathbf1_{\{|D|\ge N\}}U(z)\xi\|^2
                       \le 2B^2 e^{-2\pi c Nu/\rho}.
$$
将该尾界对 $2\sigma e^{2\sigma N}\,dN$ 积分给 (2)，例如取 $c_*=\pi c/2$。不需要在 $u=0$ 保留任何固定的正解析半径。
